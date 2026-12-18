"""Process-tree cleanup, the run matrix's stop/skip rules, and how summarize.py shows a run
that did not finish. Processes and results are stand-ins; nothing is started.

  python -B -m unittest discover -s tools/bench_cpu
"""
import io
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness      # noqa: E402
import run_all      # noqa: E402


class Error(Exception):
    pass


class Gone(Error):
    pass


class Denied(Error):
    pass


class Process:
    def __init__(self, pid, children=()):
        self.pid, self.below, self.killed = pid, list(children), False

    def children(self, recursive=False):
        return self.below

    def kill(self):
        self.killed = True


class Refusing(Process):
    def kill(self):
        raise Denied('refuses to stop')


class Unlistable(Process):
    def children(self, recursive=False):
        raise Denied('cannot list')


def make_psutil(table):
    def process(pid):
        if pid not in table:
            raise Gone(pid)
        return table[pid]

    def wait_procs(procs, timeout=None):
        alive = [p for p in procs if isinstance(p, Surviving)]
        return [p for p in procs if p not in alive], alive
    return mock.Mock(NoSuchProcess=Gone, Error=Error, Process=process, wait_procs=wait_procs)


class Surviving(Process):
    """Takes the kill without complaint and stays."""


class Cleanup(unittest.TestCase):
    def test_a_benchmark_gone_before_its_tree_is_listed_is_not_called_clean(self):
        child = mock.Mock(pid=1)
        with mock.patch.dict(sys.modules, psutil=make_psutil({9: Process(9)})):
            cleanup = harness.kill_tree(child)
        self.assertTrue(cleanup.dirty)
        child.wait.assert_called_once()      # reaped all the same


class Timeout(unittest.TestCase):
    def _run(self, bench, runner, other):
        table = {p.pid: p for p in (bench, runner, other)}
        child = mock.Mock(pid=bench.pid)
        child.wait.side_effect = [subprocess.TimeoutExpired('bench', 1), 0]
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.dict(sys.modules, psutil=make_psutil(table)), \
                mock.patch.object(harness.subprocess, 'Popen', return_value=child):
            return harness.run_one(['bench'], Path(d) / 'run.log', 1), child

    def assert_benchmark_stopped(self, child):
        child.kill.assert_called_once_with()
        self.assertEqual(child.wait.call_count, 2)      # the timed-out wait, then the one after the kill

    def test_an_unrelated_runner_survives(self):
        runner, other = Process(2), Process(9)
        outcome, child = self._run(Process(1, [runner]), runner, other)
        self.assertTrue(outcome.timed_out)
        self.assertEqual(outcome.leftover.issues, [])
        self.assertEqual((runner.killed, other.killed), (True, False))
        self.assert_benchmark_stopped(child)

    def test_cleanup_continues_when_one_child_refuses(self):
        runner, other = Refusing(2), Process(9)
        outcome, child = self._run(Process(1, [runner]), runner, other)
        self.assertTrue(outcome.timed_out)
        self.assertEqual([str(i) for i in outcome.leftover.issues], ['2: refuses to stop'])
        self.assertFalse(other.killed)
        self.assert_benchmark_stopped(child)

    def test_a_child_that_outlives_the_kill_is_reported(self):
        runner, other = Surviving(2), Process(9)
        outcome, child = self._run(Process(1, [runner]), runner, other)
        self.assertEqual([str(i) for i in outcome.leftover.issues], ['2: still running after kill'])
        self.assert_benchmark_stopped(child)

    def test_the_benchmark_is_stopped_when_its_children_cannot_be_listed(self):
        runner, other = Process(2), Process(9)
        outcome, child = self._run(Unlistable(1), runner, other)
        self.assertTrue(outcome.timed_out)
        self.assertEqual([str(i) for i in outcome.leftover.issues], ['1: could not list what it started: cannot list'])
        self.assertFalse(other.killed)
        self.assert_benchmark_stopped(child)


class Matrix(unittest.TestCase):
    def _main(self, outcome):
        """(exit code of main, or None when it finished; how many runs started) when every run ends
        with the given outcome."""
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(sys, 'argv', ['run_all.py', '--checkout', d, '--data', d]), \
                mock.patch.object(run_all, 'HERE', Path(d)), \
                mock.patch.object(run_all.checkout, 'commit', return_value='abc'), \
                mock.patch.object(run_all.time, 'sleep'), \
                mock.patch('builtins.print'), \
                mock.patch.object(run_all, 'run_one', return_value=outcome) as run_one:
            try:
                run_all.main()
                stopped = None
            except SystemExit as e:
                stopped = e.code
        return stopped, run_one.call_count

    def test_no_further_run_starts_when_something_may_be_left_running(self):
        outcome = harness.Outcome(timed_out=True, leftover=harness.Cleanup([harness.Issue(2, 'refuses to stop')]))
        stopped, runs = self._main(outcome)
        self.assertTrue(stopped)
        self.assertEqual(runs, 1)

    def test_no_further_run_starts_after_a_failed_run(self):
        stopped, runs = self._main(harness.Outcome(exit_code=2))
        self.assertTrue(stopped)
        self.assertEqual(runs, 1)

    def test_the_other_runs_go_on_after_a_good_run_or_a_clean_timeout(self):
        for outcome in (harness.Outcome(exit_code=0), harness.Outcome(timed_out=True)):
            with self.subTest(outcome=outcome):
                self.assertEqual(self._main(outcome), (None, 4))

    def test_a_run_that_ends_badly_after_saying_finished_is_run_again(self):
        for outcome in (harness.Outcome(exit_code=1),
                        harness.Outcome(timed_out=True),
                        harness.Outcome(timed_out=True, leftover=harness.Cleanup([harness.Issue(2, 'refuses to stop')]))):
            started = []

            def stand_in(command, out_log, timeout):
                out = Path(command[command.index('--out') + 1])
                started.append(out.name)
                if len(started) > 1 and out.name.split('_')[0] != started[0].split('_')[0]:
                    return harness.Outcome(exit_code=0)
                out.write_text(json.dumps({'checkout_commit': 'abc', 'turns': [1], 'finished': 'now'}), encoding='utf-8')
                return outcome if len(started) == 1 else harness.Outcome(exit_code=0)

            with self.subTest(outcome=outcome), tempfile.TemporaryDirectory() as d, \
                    mock.patch.object(sys, 'argv', ['run_all.py', '--checkout', d, '--data', d]), \
                    mock.patch.object(run_all, 'HERE', Path(d)), \
                    mock.patch.object(run_all.checkout, 'commit', return_value='abc'), \
                    mock.patch.object(run_all.time, 'sleep'), \
                    mock.patch('builtins.print'), \
                    mock.patch.object(run_all, 'run_one', side_effect=stand_in):
                try:
                    run_all.main()
                except SystemExit:
                    pass
                kept = json.loads((Path(d) / 'results' / 'abc' / started[0]).read_text(encoding='utf-8'))
                expected = {'checkout_commit': 'abc', 'turns': [1]}
                if outcome.timed_out:
                    expected['timeout'] = True
                else:
                    expected['exit'] = outcome.exit_code
                if outcome.leftover.issues:
                    expected['left'] = [str(i) for i in outcome.leftover.issues]
                self.assertEqual(kept, expected)
                first, before = started[0], len(started)
                run_all.main()
                again = [n for n in started[before:] if n.split('_')[0] == first.split('_')[0]]
                self.assertTrue(again)
                self.assertNotIn(first, again)      # a file of its own
                self.assertEqual(json.loads((Path(d) / 'results' / 'abc' / first).read_text(encoding='utf-8')), expected)


    def test_every_outcome_and_file_state_agrees_on_whether_the_case_is_run_again(self):
        """What a run left in its result file, whatever the outcome: it is run again at the next start
        exactly when it did not finish, and the file is never written over by that next start."""
        files = {'finished': json.dumps({'checkout_commit': 'abc', 'turns': [1], 'finished': 'now'}),
                 'unfinished': json.dumps({'checkout_commit': 'abc', 'turns': [1]}),
                 'unreadable': '{"turns": [', 'none': None}
        outcomes = (harness.Outcome(exit_code=0), harness.Outcome(exit_code=1), harness.Outcome(timed_out=True),
                    harness.Outcome(timed_out=True, leftover=harness.Cleanup([harness.Issue(2, 'refuses to stop')])))
        for outcome in outcomes:
            for state, text in files.items():
                started = []

                def stand_in(command, out_log, timeout):
                    out = Path(command[command.index('--out') + 1])
                    started.append(out.name)
                    out.with_suffix('.log').write_text('', encoding='utf-8')      # run_one opens it, whatever happens
                    if len(started) == 1 and text is not None:
                        out.write_text(text, encoding='utf-8')
                    return outcome if len(started) == 1 else harness.Outcome(exit_code=0)

                with self.subTest(outcome=outcome.describe(), file=state), tempfile.TemporaryDirectory() as d, \
                        mock.patch.object(sys, 'argv', ['run_all.py', '--checkout', d, '--data', d]), \
                        mock.patch.object(run_all, 'HERE', Path(d)), \
                        mock.patch.object(run_all.checkout, 'commit', return_value='abc'), \
                        mock.patch.object(run_all.time, 'sleep'), \
                        mock.patch('builtins.print'), \
                        mock.patch.object(run_all, 'run_one', side_effect=stand_in):
                    try:
                        run_all.main()
                    except SystemExit:
                        pass
                    first = started[0]
                    path = Path(d) / 'results' / 'abc' / first
                    done = path.exists() and harness.is_complete(harness.read_result(path), 'abc')
                    self.assertEqual(done, outcome.finished and state == 'finished')
                    before = path.read_text(encoding='utf-8') if path.exists() else None
                    count = len(started)
                    run_all.main()
                    again = [n for n in started[count:] if n.split('_')[0] == first.split('_')[0]]
                    self.assertEqual(bool(again), not done)
                    self.assertNotIn(first, again)
                    self.assertEqual(path.read_text(encoding='utf-8') if path.exists() else None, before)

    def test_a_run_that_wrote_no_result_still_gets_one_for_the_summary(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(sys, 'argv', ['run_all.py', '--checkout', d, '--data', d]), \
                mock.patch.object(run_all, 'HERE', Path(d)), \
                mock.patch.object(run_all.checkout, 'commit', return_value='abc'), \
                mock.patch.object(run_all.time, 'sleep'), \
                mock.patch('builtins.print'), \
                mock.patch.object(run_all, 'run_one', return_value=harness.Outcome(exit_code=1)):
            earlier = Path(d) / 'results' / 'abc' / '26b-a4b-full-default.json'
            earlier.parent.mkdir(parents=True)
            earlier.write_text(json.dumps({'checkout_commit': 'abc', 'turns': [1], 'timeout': True}), encoding='utf-8')
            before = earlier.read_text(encoding='utf-8')
            with self.assertRaises(SystemExit):
                run_all.main()
            self.assertEqual(earlier.read_text(encoding='utf-8'), before)
            new = [json.loads(f.read_text(encoding='utf-8')) for f in earlier.parent.glob('*_*.json')]
        self.assertEqual(new, [{'checkout_commit': 'abc', 'model': 'gemma-4-26B-A4B-it-UD-Q4_K_M.gguf', 'cap': 'full',
                                'limits': 'default', 'turns': [], 'exit': 1}])

    def test_a_finished_case_is_skipped_under_either_name_and_no_name_is_used_twice(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(run_all.time, 'strftime', return_value='T'):
            results = Path(d)
            self.assertEqual(run_all.new_result(results, 'c').name, 'c_T.json')
            (results / 'c_T.log').write_text('', encoding='utf-8')
            self.assertEqual(run_all.new_result(results, 'c').name, 'c_T-2.json')
            record = json.dumps({'checkout_commit': 'abc', 'finished': 'now'})
            for name in ('c.json', 'c_T.json'):
                self.assertIsNone(run_all.finished_result(results, 'c', 'abc'))
                (results / name).write_text(record, encoding='utf-8')
                self.assertEqual(run_all.finished_result(results, 'c', 'abc').name, name)
                (results / name).unlink()


class Summary(unittest.TestCase):
    def _lines(self, text=None, **extra):
        turn = {'label': 'short', 'total_s': 1, 'rounds': [], 'runner_pid_before': None, 'runner_pid_after': None,
                'stop_to_end_s': None, 'runner_peak_rss_gb': 1, 'min_available_gb': 0.3}
        result = {'model': 'x-it.gguf', 'cap': 'full', 'limits': 'default', 'turns': [turn], **extra}
        with tempfile.TemporaryDirectory() as d:
            script = Path(d) / 'summarize.py'
            script.write_bytes((Path(__file__).resolve().parent / 'summarize.py').read_bytes())
            out = Path(d) / 'results' / 'abc' / 'x.json'
            out.parent.mkdir(parents=True)
            out.write_text(json.dumps(result) if text is None else text, encoding='utf-8')
            printed = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
            with mock.patch.object(sys, 'stdout', printed):
                runpy.run_path(str(script))
            printed.seek(0)
            return printed.read().splitlines()

    def test_a_recorded_reason_is_kept(self):
        self.assertTrue(any('runner killed, committed memory at 98% of the limit' in line
                            for line in self._lines(memory_abort=True, memory_abort_reason='committed memory at 98% of the limit')))

    def test_an_older_result_without_one_names_no_measure(self):
        self.assertTrue(any('runner killed, memory guard' in line for line in self._lines(memory_abort=True)))

    def test_a_failed_run_is_shown_with_its_measurements(self):
        lines = self._lines(exit=1)
        self.assertTrue(any('NOT FINISHED: exit 1' in line for line in lines))
        self.assertTrue(any('| short | 1 |' in line for line in lines))       # the turn row is kept

    def test_a_timeout_is_shown_with_what_was_left(self):
        lines = self._lines(timeout=True, left=['2: refuses to stop'])
        self.assertTrue(any('NOT FINISHED: timed out; left: 2: refuses to stop' in line for line in lines))
        self.assertTrue(any('| short | 1 |' in line for line in lines))

    def test_a_run_that_measured_no_turn_still_shows_how_it_ended(self):
        lines = self._lines(turns=[], timeout=True, left=['2: refuses to stop'], memory_abort=True)
        self.assertTrue(any('NOT FINISHED: timed out; left: 2: refuses to stop' in line for line in lines))
        self.assertTrue(any('MEMORY ABORT' in line for line in lines))
        lines = self._lines(turns=[], error='local AI not available after discover', exit=2)
        self.assertTrue(any('NOT FINISHED: exit 2' in line for line in lines))

    def test_an_unreadable_result_is_named(self):
        lines = self._lines(text='{"model": "x')
        self.assertTrue(any('UNREADABLE RESULT: x.json' in line for line in lines))

    def test_a_file_that_is_not_a_result_object_is_named(self):
        for text in ('123', '[]', '"x"', 'true'):
            with self.subTest(text=text):
                self.assertTrue(any('UNREADABLE RESULT' in line for line in self._lines(text=text)))

    def test_every_row_has_the_header_columns(self):
        for lines in (self._lines(text='{'), self._lines(turns=[], exit=1, memory_abort=True), self._lines()):
            self.assertEqual({line.count('|') for line in lines}, {17})

    def test_an_interrupted_run_is_shown_as_unfinished_with_its_saved_turns(self):
        lines = self._lines()      # turns saved, and neither 'finished' nor an exit reason written
        self.assertTrue(any('NOT FINISHED: interrupted: no finished marker' in line for line in lines))
        self.assertTrue(any('| short | 1 |' in line for line in lines))

    def test_a_run_is_shown_as_unfinished_exactly_when_run_all_would_run_it_again(self):
        for finished in (None, 'now'):
            for marks in ({}, {'exit': 1}, {'timeout': True}, {'timeout': True, 'left': ['2: refuses to stop']}):
                for turns in (None, []):
                    extra = {**marks, **({'finished': finished} if finished else {}), **({} if turns is None else {'turns': turns})}
                    with self.subTest(**{k: str(v) for k, v in extra.items()}):
                        shown = any('NOT FINISHED' in line for line in self._lines(**extra))
                        record = {'checkout_commit': 'abc', 'turns': [1] if turns is None else turns, **extra}
                        self.assertEqual(shown, not harness.is_complete(record, 'abc'))

    def test_a_clean_older_result_has_no_unfinished_note(self):
        self.assertFalse(any('NOT FINISHED' in line for line in self._lines(finished='now')))


if __name__ == '__main__':
    unittest.main()

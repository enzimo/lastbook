"""The parts of the benchmark driver that are easy to get wrong, kept in one module.

* owning a run's process tree: stop the benchmark process and everything it started, and nothing
  else, even when a child refuses to stop or the tree cannot be listed;
* what a finished run is: the same rule decides whether run_all.py skips a case and whether
  summarize.py shows it as finished;
* how a run ended: its exit code, a timeout, and any process left running, recorded in the result
  JSON instead of being guessed from it later.

No process is started here except by run_one(). The rest is plain data, so the rules are tested
once, with stand-in process objects.
"""
import json
import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

KILL_WAIT = 10.0     # seconds to wait for a process we asked to stop before reporting it left running


@dataclass(frozen=True)
class Issue:
    """One process kill_tree() could not confirm stopped."""
    pid: int
    reason: str

    def __str__(self):
        return f'{self.pid}: {self.reason}'


@dataclass
class Cleanup:
    """What kill_tree() did. 'issues' is empty when every process the run owned was seen to stop;
    otherwise each entry names a process that, or whose children, may still be running."""
    issues: list = field(default_factory=list)

    @property
    def dirty(self):
        return bool(self.issues)


@dataclass
class Outcome:
    """How one run ended."""
    timed_out: bool = False
    exit_code: int | None = None   # None only when the run timed out and we killed it before it exited
    leftover: Cleanup = field(default_factory=Cleanup)

    @property
    def finished(self):
        return not self.timed_out and self.exit_code == 0 and not self.leftover.dirty

    @property
    def failed(self):
        return not self.timed_out and self.exit_code != 0

    @property
    def must_stop(self):
        """The matrix must stop before the next run: a model may still be loaded (it would skew
        every later figure), or the run errored in a way that would repeat."""
        return self.leftover.dirty or self.failed

    def describe(self):
        base = 'timeout' if self.timed_out else f'exit {self.exit_code}'
        if self.leftover.dirty:
            base += '; left: ' + ', '.join(map(str, self.leftover.issues))
        return base


def kill_tree(child):
    """Stop one benchmark process and everything it started, and nothing else.

    The tree is read before anything is killed, so a runner the benchmark started is stopped even
    if it was reparented meanwhile, while a runner someone else started from the same checkout is
    not touched. The benchmark itself is always stopped and reaped, even when its children cannot
    be listed. A benchmark that exited before its tree could be listed counts as that too: what it
    started may live on. Returns a Cleanup."""
    import psutil       # here, so that summarize.py, which imports this module, does not need it
    issues, killed = [], []
    try:
        below = psutil.Process(child.pid).children(recursive=True)
    except psutil.Error as e:
        issues.append(Issue(child.pid, f'could not list what it started: {e}'))
        below = []
    for p in below:
        try:
            p.kill()
            killed.append(p)
        except psutil.NoSuchProcess:
            pass
        except psutil.Error as e:
            issues.append(Issue(p.pid, str(e)))
    _stop_parent(child, issues)
    # after the parent: elsewhere than Windows a killed child stays listed until its parent is gone
    _, alive = psutil.wait_procs(killed, timeout=KILL_WAIT)
    issues.extend(Issue(p.pid, 'still running after kill') for p in alive)
    return Cleanup(issues)


def _stop_parent(child, issues):
    try:
        child.kill()
    except OSError as e:
        issues.append(Issue(child.pid, str(e)))
    try:
        child.wait(timeout=KILL_WAIT)
    except subprocess.TimeoutExpired:
        issues.append(Issue(child.pid, 'still running after kill'))
    except OSError as e:
        issues.append(Issue(child.pid, f'wait: {e}'))


def run_one(command, out_log, timeout):
    """Run one benchmark subprocess and report how it ended. On a timeout (or Ctrl+C) the process
    tree is stopped here, so a loaded model is not left behind."""
    with open(out_log, 'w', encoding='utf-8') as f:
        child = subprocess.Popen(command, stdout=f, stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONUTF8='1'))
        try:
            return Outcome(exit_code=child.wait(timeout=timeout))
        except subprocess.TimeoutExpired:
            return Outcome(timed_out=True, leftover=kill_tree(child))
        except BaseException:                    # Ctrl+C: do not leave a model loaded
            leftover = kill_tree(child)
            if leftover.dirty:
                print('may still be running: ' + ', '.join(map(str, leftover.issues)), flush=True)
            raise


def read_result(path):
    """The result record, or None when the file is missing, malformed, or not a result object."""
    try:
        record = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return record if isinstance(record, dict) else None


def write_result(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding='utf-8')


def is_clean(record):
    """A result that finished and was not later marked failed, timed out, or left running. The same
    rule as outcome_note(): a result is clean exactly when that has nothing to say."""
    return record is not None and not outcome_note(record)


def is_complete(record, commit):
    """Whether run_all.py can reuse this result for the given checkout commit."""
    return is_clean(record) and record.get('checkout_commit') == commit


def outcome_note(record):
    """Why a run did not finish, or '' when it did: it timed out, exited with an error, left a process
    running, or never wrote 'finished' (interrupted: its turns so far were saved as they ended). An
    older result that has 'finished' and none of the markers reads as finished."""
    if record is None:
        return ''
    parts = []
    if 'timeout' in record or record.get('exit') == 'timeout':
        parts.append('timed out')
    elif 'exit' in record:
        parts.append(f'exit {record["exit"]}')
    if record.get('left'):
        parts.append('left: ' + ', '.join(record['left']))
    if not parts and record.get('finished') is None:
        parts.append('interrupted: no finished marker')
    return '; '.join(parts)


def mark_incomplete(path, outcome, case):
    """bench_one writes 'finished' before it stops the model, so a run that then fails or hangs
    would be skipped next time. Record how it ended, keep the measured turns for the summary, and
    take 'finished' away so the next start runs the case again. A run that wrote no result gets one
    made from case (commit, model, cap, limits), so the summary still shows it. A result that cannot
    be read is left as it is: the summary names it."""
    record = read_result(path)
    if record is None:
        if path.exists():
            return
        record = dict(case, turns=[])
    record.pop('finished', None)
    if outcome.timed_out:
        record['timeout'] = True
    else:
        record['exit'] = outcome.exit_code
    if outcome.leftover.issues:
        record['left'] = [str(i) for i in outcome.leftover.issues]
    write_result(path, record)

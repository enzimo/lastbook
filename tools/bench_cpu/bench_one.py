"""One benchmark run of the local AI on the CPU only: one model, one core cap, one set of limits. See README.md.

Needs a checkout of 1.1.20 or #547 with that version's test_models patch applied, a runner built from it without
ggml-vulkan.dll, and a data folder with the library and the model under models/. For example:
  python -B bench_one.py --checkout ../lastbook-547 --data /path/to/LastbookData --model gemma-4-26B-A4B-it-UD-Q4_K_M.gguf
         --cap half --limits default --out results/26b-half-default.json
Writes one JSON file with every event and phase timing. Prints the runner's log lines as they come.
"""
import argparse
import json
import os
import sys
import threading
import time
from pathlib import Path

try:
    import psutil
except ImportError:
    sys.exit('psutil is needed for the benchmark: pip install psutil')

import checkout

sys.stdout.reconfigure(encoding='utf-8')     # answers have non-ASCII text; a redirect on Windows would use cp1252
p = argparse.ArgumentParser()
p.add_argument('--checkout', required=True)
p.add_argument('--data', default=os.environ.get('LASTBOOK_DATA'), required=not os.environ.get('LASTBOOK_DATA'))
p.add_argument('--model', required=True)
p.add_argument('--cap', choices=['full', 'half'], required=True)
p.add_argument('--limits', choices=['default', 'open'], required=True)
p.add_argument('--out', required=True)
p.add_argument('--expect-commit', help='the checkout commit run_all.py recorded; abort if the checkout is at another')
# Kill the runner only when committed memory nears the commit limit (RAM + page file). Free memory is no guide: Windows
# keeps it near 0.3 GB by trimming the model's file-mapped pages, which a 26B run on 32 GB does all the time.
p.add_argument('--max-commit-pct', type=float, default=float(os.environ.get('BENCH_MAX_COMMIT_PCT') or 97))
a = p.parse_args()
a.checkout = str(Path(a.checkout).resolve())
a.data = str(Path(a.data).resolve())
out = Path(a.out).resolve()
at_commit = checkout.commit(a.checkout)
if a.expect_commit and at_commit != a.expect_commit:
    sys.exit(f'{a.checkout} is at {at_commit!r}, not {a.expect_commit!r}; re-run run_all.py after the checkout settles.')
if 'LASTBOOK_TEST_THREADS' not in (Path(a.checkout) / 'llm_local.py').read_text(encoding='utf-8'):
    sys.exit('Apply the test_models patch to the checkout first: without it the thread count and state file are not set.')

# Core caps, written for an 8-core, 16-thread CPU. full: every core, 8 threads (the app's own choice there).
# half: the first 8 logical CPUs (4 cores) and 4 threads. The runner inherits the affinity.
if a.cap == 'half':
    psutil.Process().cpu_affinity(list(range(8)))
    os.environ['LASTBOOK_TEST_THREADS'] = '4'
else:
    os.environ['LASTBOOK_TEST_THREADS'] = '8'

out.parent.mkdir(parents=True, exist_ok=True)
os.environ['LASTBOOK_DATA'] = a.data
os.environ['LASTBOOK_TEST_MODEL'] = str(Path(a.data) / 'models' / a.model)
os.environ['LASTBOOK_TEST_STATE'] = str(out.with_suffix('.state.json'))
os.environ['LASTBOOK_AI_TRACE_PHASES'] = '1'
os.environ['LASTBOOK_AI_IDLE_S'] = '3600'
if a.limits == 'open':     # how long the answer really needs, with the time limits out of the way
    for k in ('LASTBOOK_AI_CHAT_S', 'LASTBOOK_AI_ROUND_S', 'LASTBOOK_AI_PROMPT_STALL_S', 'LASTBOOK_AI_TOKEN_STALL_S',
              'LASTBOOK_AI_FIRST_WAIT_S', 'LASTBOOK_AI_NEXT_WAIT_S'):
        os.environ[k] = '86000'

os.environ['LASTBOOK_LOCAL_AI'] = '1'
sys.path.insert(0, a.checkout)
os.chdir(a.checkout)
import llm_local      # noqa: E402
import assistant      # noqa: E402
import server         # noqa: E402
server.init(no_index=True)     # as the desktop app does, without the background index update (it would use the CPU)

SHORT = 'How do I make water safe to drink by boiling it?'
LONG = ('Someone cut their lower leg deeply with an axe while chopping wood. It is bleeding a lot and we are three hours '
        'from a hospital. Step by step: how do I stop the bleeding, when should I use a tourniquet and how, how do I clean '
        'and dress the wound once the bleeding is under control, and what signs of infection should I watch for over the '
        'next few days?')
# The Stop test needs a question the model has not just read: a repeated prompt is answered from the runner's cache.
STOP_Q = ('A child fell from a tree and hurt their arm. It is swollen and bent and they cannot move their fingers well. '
          'How do I splint it, how do I check that the splint is not too tight, and what should I watch for on the way to help?')
FOLLOW = 'And if the bleeding starts again after a few hours, what should I do?'

# Timings are taken around the app's own calls, so they read the same on 1.1.20 and on #547. A round is one model call;
# its figures are the runner's own "done" event.
rounds, loads = [], []
real_generate, real_ensure = llm_local.LOCAL.generate, llm_local.LOCAL.ensure_running


def timed_generate(*args, **kwargs):
    started = time.monotonic()
    try:
        done = real_generate(*args, **kwargs)
    except Exception as e:
        rounds.append({'error': str(e), 'wall_s': round(time.monotonic() - started, 2)})
        raise
    rounds.append({**done, 'wall_s': round(time.monotonic() - started, 2)})
    return done


def timed_ensure(*args, **kwargs):
    started = time.monotonic()
    try:
        return real_ensure(*args, **kwargs)
    finally:
        if time.monotonic() - started >= 0.5:      # anything shorter found the model already loaded
            loads.append(round(time.monotonic() - started, 2))


llm_local.LOCAL.generate, llm_local.LOCAL.ensure_running = timed_generate, timed_ensure

record = {'checkout_commit': at_commit, 'time_limits_in_code': hasattr(llm_local, 'ROUND_WAIT'),
          'model': a.model, 'cap': a.cap, 'limits': a.limits, 'threads': os.environ['LASTBOOK_TEST_THREADS'],
          'affinity': psutil.Process().cpu_affinity(), 'started': time.strftime('%Y-%m-%d %H:%M:%S'), 'turns': [],
          'memory_abort': False}


def save():
    out.write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding='utf-8')


# Memory watch: peak working set of the runner, the lowest available memory, and committed memory, which is what the
# guard goes by.
peak = {'runner_rss': 0, 'min_available': psutil.virtual_memory().available, 'commit_pct': 0.0}


def commit_pct():
    """Committed memory as a percentage of the commit limit (Windows), or None when Windows will not say. Elsewhere the
    nearest figure psutil has: the share of RAM and swap that is in use."""
    if os.name != 'nt':
        ram, swap = psutil.virtual_memory(), psutil.swap_memory()
        return 100.0 * (1 - (ram.available + swap.free) / (ram.total + swap.total))
    import ctypes
    from ctypes import wintypes

    class PI(ctypes.Structure):
        _fields_ = [('cb', wintypes.DWORD), ('CommitTotal', ctypes.c_size_t), ('CommitLimit', ctypes.c_size_t),
                    ('CommitPeak', ctypes.c_size_t), ('PhysicalTotal', ctypes.c_size_t),
                    ('PhysicalAvailable', ctypes.c_size_t), ('SystemCache', ctypes.c_size_t),
                    ('KernelTotal', ctypes.c_size_t), ('KernelPaged', ctypes.c_size_t),
                    ('KernelNonpaged', ctypes.c_size_t), ('PageSize', ctypes.c_size_t),
                    ('HandleCount', wintypes.DWORD), ('ProcessCount', wintypes.DWORD), ('ThreadCount', wintypes.DWORD)]
    pi = PI(cb=ctypes.sizeof(PI))
    if not ctypes.windll.psapi.GetPerformanceInfo(ctypes.byref(pi), pi.cb):
        return None
    return 100.0 * pi.CommitTotal / pi.CommitLimit
watching = threading.Event()


def watch():
    while not watching.is_set():
        try:
            vm = psutil.virtual_memory()
            peak['min_available'] = min(peak['min_available'], vm.available)
            proc = llm_local.LOCAL.proc
            if proc and proc.poll() is None:
                rss = psutil.Process(proc.pid).memory_info().rss
                peak['runner_rss'] = max(peak['runner_rss'], rss)
                pct = commit_pct()
                if pct is not None:
                    peak['commit_pct'] = max(peak['commit_pct'], pct)
                    if pct > a.max_commit_pct:
                        record['memory_abort'] = True
                        record['memory_abort_reason'] = f'committed memory at {pct:.0f}% of the limit'
                        print(f'BENCH: committed memory at {pct:.0f}% of the limit, killing the runner', flush=True)
                        proc.kill()
        except (psutil.Error, OSError, AttributeError):
            pass
        time.sleep(0.5)


threading.Thread(target=watch, daemon=True).start()

t = time.monotonic()
while llm_local.LOCAL.state in ('absent', 'checking', 'measuring') and time.monotonic() - t < 900:   # init starts discover
    time.sleep(0.5)
record['discover_s'] = round(time.monotonic() - t, 1)
record['status'] = llm_local.LOCAL.status()
record['fit'] = getattr(llm_local.LOCAL, 'fit', None)
print('BENCH: status', json.dumps(record['status'], ensure_ascii=False)[:400], flush=True)
save()
if not assistant.local_on():
    record['error'] = 'local AI not available after discover'
    save()
    sys.exit(2)


def turn(label, history, stop_after_prompt_s=None):
    """One question. stop_after_prompt_s: press Stop that many seconds after the model starts reading the question."""
    events, t0 = [], time.monotonic()
    prompt_seen, stop_at = [None], [None]
    rounds.clear()
    loads.clear()

    def emit(ev):
        now = round(time.monotonic() - t0, 2)
        ev = dict(ev)
        if ev.get('type') == 'delta':
            events.append({'t': now, 'type': 'delta', 'n': len(ev.get('text') or '')})
            return
        events.append({'t': now, **{k: v for k, v in ev.items() if k not in ('sources', 'answer', 'consulted')},
                       **({'answer_chars': len(ev['answer'])} if isinstance(ev.get('answer'), str) else {})})
        if ev.get('type') == 'done':
            events[-1]['answer_start'] = ev.get('answer', '')[:300]

    def cancelled():
        if stop_after_prompt_s is None:
            return False
        if prompt_seen[0] is None:
            # the model has the question once it is loaded and the answer holds the lock
            if llm_local.LOCAL.state == 'ready' and llm_local.LOCAL.gen_lock.locked():
                prompt_seen[0] = time.monotonic()
            return False
        if time.monotonic() - prompt_seen[0] >= stop_after_prompt_s:
            stop_at[0] = stop_at[0] or time.monotonic()
            return True
        return False

    peak['runner_rss'] = 0
    peak['min_available'] = psutil.virtual_memory().available
    peak['commit_pct'] = 0.0
    pid_before = llm_local.LOCAL.proc.pid if llm_local.LOCAL.proc else None
    print(f'BENCH: turn {label} start', flush=True)
    try:
        assistant.chat(history, None, emit, cancelled)
        err = None
    except Exception as e:      # recorded, the next turn still runs
        err = f'{type(e).__name__}: {e}'
    end = time.monotonic()
    proc = llm_local.LOCAL.proc
    rec = {'label': label, 'total_s': round(end - t0, 1), 'exception': err, 'load_s': list(loads), 'rounds': list(rounds),
           'first_text_s': next((e['t'] for e in events if e['type'] == 'delta'), None), 'events': events,
           'stop_pressed_s': round(stop_at[0] - t0, 2) if stop_at[0] else None,
           'stop_to_end_s': round(end - stop_at[0], 2) if stop_at[0] else None,
           'runner_pid_before': pid_before, 'runner_pid_after': proc.pid if proc and proc.poll() is None else None,
           'runner_peak_rss_gb': round(peak['runner_rss'] / 2**30, 2),
           'min_available_gb': round(peak['min_available'] / 2**30, 2),
           'commit_peak_pct': round(peak['commit_pct'], 1)}
    last = next((e for e in reversed(events) if e.get('type') in ('done', 'stopped', 'error')), None)
    rec['ended_with'] = last
    record['turns'].append(rec)
    save()
    print(f'BENCH: turn {label} end after {rec["total_s"]} s: {json.dumps(last, ensure_ascii=False)[:300]}', flush=True)
    return rec


user = lambda q: [{'role': 'user', 'content': q}]
if os.environ.get('BENCH_SMOKE'):
    turn('smoke: short', user(SHORT))
elif a.limits == 'default':
    turn('short (includes model load)', user(SHORT))
    turn('long', user(LONG))
    turn('stop 5 s into reading the question', user(STOP_Q), stop_after_prompt_s=5)
    turn('next question after the stop', user(SHORT))
else:
    first = turn('long, no limits (includes model load)', user(LONG))
    done = first['ended_with'] or {}
    turn('follow-up, no limits', user(LONG) + [{'role': 'assistant', 'content': done.get('answer_start') or 'Press firmly on the wound.'},
                                               {'role': 'user', 'content': FOLLOW}])

watching.set()
record['finished'] = time.strftime('%Y-%m-%d %H:%M:%S')
save()
llm_local.LOCAL.stop('benchmark finished') if hasattr(llm_local.LOCAL, 'stop') else None

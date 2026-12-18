"""Turns results/<commit>/*.json into one Markdown table: python -B summarize.py > SUMMARY.md"""
import sys
from pathlib import Path

from harness import outcome_note, read_result

sys.stdout.reconfigure(encoding='utf-8')     # the table has non-ASCII marks; a redirect on Windows would use cp1252
HERE = Path(__file__).resolve().parent
rows = ['| commit | model | cores | limits | turn | total s | ended | prompt tokens | read question s | wrote s | tokens out | Stop to end s | runner kept | runner peak GB | min free GB | commit peak % |',
        '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
for f in sorted(HERE.glob('results/*/*.json')):
    if f.name.endswith('.state.json'):
        continue
    r = read_result(f)
    if r is None:      # a half-written file, say: name it, so the run does not just vanish from the table
        rows.append(f"| {f.parent.name} | {f.stem} | | | UNREADABLE RESULT: {f.name} | | | | | | | | | | | |")
        continue
    model = r['model'].split('-it')[0].replace('gemma-4-', '')
    cores = '8 (8 thr)' if r['cap'] == 'full' else '4 (4 thr)'
    if r.get('error') or not r.get('turns'):
        rows.append(f"| {f.parent.name} | {model} | {cores} | {r['limits']} | — | — | {r.get('error', 'no turns')} | | | | | | | | | |")
    for t in [] if r.get('error') else r.get('turns') or []:
        n_prompt, prompt_ms, gen_ms, n_gen = (sum(x.get(k) or 0 for x in t['rounds'])
                                              for k in ('n_prompt', 'prompt_ms', 'gen_ms', 'n_gen'))
        end = t.get('ended_with') or {}
        ended = end.get('type', '?')
        if ended == 'error':
            ended += f" ({end.get('reason') or end.get('error')})"
        if end.get('incomplete'):
            ended += f" [incomplete: {end['incomplete']}]"
        if t.get('exception'):
            ended += f" EXC {t['exception'][:60]}"
        kept = '—' if t['runner_pid_before'] is None else ('yes' if t['runner_pid_after'] == t['runner_pid_before'] else 'no')
        rows.append(f"| {f.parent.name} | {model} | {cores} | {r['limits']} | {t['label']} | {t['total_s']} | {ended} | {n_prompt or ''} | "
                    f"{prompt_ms / 1000:.0f} | {gen_ms / 1000:.0f} | {n_gen or ''} | {t['stop_to_end_s'] or ''} | {kept} | "
                    f"{t['runner_peak_rss_gb']} | {t['min_available_gb']} | {t.get('commit_peak_pct', '')} |")
    if r.get('memory_abort'):
        rows.append(f"| {f.parent.name} | {model} | {cores} | {r['limits']} | MEMORY ABORT: runner killed, {r.get('memory_abort_reason') or 'memory guard'} | | | | | | | | | | | |")
    note = outcome_note(r)
    if note:
        rows.append(f"| {f.parent.name} | {model} | {cores} | {r['limits']} | NOT FINISHED: {note} ({f.name}) | | | | | | | | | | | |")
print('\n'.join(rows))

# Local AI on the CPU only: time-limit benchmark

Measures how long a Chat question takes without a GPU, on Lastbook 1.1.20 or on the code of
[#547](https://github.com/Immortal-Protocols/lastbook/pull/547), which adds time limits. A development tool; the app does
not use it.

## Files

| file | what it does |
| --- | --- |
| `bench_one.py` | one process: one model, one core cap, one set of limits; writes every event and timing to JSON |
| `run_all.py` | the four runs (two core caps, two sets of limits) for each model, one after another |
| `summarize.py` | `results/<commit>/*.json` to one Markdown table, marking runs that did not finish |
| `checkout.py` | reads the measured checkout's commit |
| `harness.py` | owns a run's process tree, what a finished run is, and how a run ended; used by `run_all.py` and `summarize.py` |
| `test_run_all.py` | process-tree cleanup, when the runs stop, and the summary's finished/memory-abort wording (stand-ins; `python -B -m unittest discover -s tools/bench_cpu`) |
| `test_models-1.1.20.patch`, `test_models-547.patch` | test-only change to `llm_local.py`; never to be merged |
| `results-2026-11-29.md` | the full table from the #547 run below |
| `results-2026-11-29-26b.md` | shipped 26B on #547 and 1.1.20, all turns finished |

## Method

1. Check out the version to measure in a second folder and apply its patch there:
   `git -C /path/to/checkout apply /path/to/tools/bench_cpu/test_models-1.1.20.patch` (for `v1.1.20`) or
   `test_models-547.patch` (for `ec68630` or `6ed920e`). The patch lets the benchmark set the runner's threads and keep
   `state.json` out of the data folder. It also lets another Gemma 4 file be loaded, without the SHA-256 check and
   without the empty thought channel. With the shipped 26B file, only the threads and the `state.json` location change.
2. Build the runner **from that checkout** (`packaging/llm`; it differs between the two), then remove `ggml-vulkan.dll`
   so llama.cpp places everything in computer memory.
3. Have a data folder with a library and the model under `models/`. Install `psutil`.
4. Close other programs, then:

       python -B run_all.py --checkout /path/to/checkout --data /path/to/LastbookData
       python -B summarize.py > results.md

   Results go to `results/<commit of the checkout>/` beside the scripts, so two versions do not share results, and
   finished runs are skipped. The checkout must be a git checkout. Local changes do not change the commit: move the
   folder away to measure an edited checkout again. A run that takes too long is stopped with the processes it started,
   and nothing else. If any of them may still be running, no further run starts: check they are gone, then start it again.
   A run that exits with an error also stops the rest.
   A run that exits with an error or times out is never marked finished, so the next start runs it again.
   The summary keeps the measured turns and adds a `NOT FINISHED` row for a run that failed or timed out, even one
   that measured none, one that was interrupted before it wrote `finished` (`interrupted: no finished marker`), and
   names a result file it cannot read.
   Each attempt writes files of its own, named with its start time, so none is written over. The summary lists every
   attempt: a `NOT FINISHED` row, naming the file, closes the rows of one that did not finish.

Core caps (written for an 8-core, 16-thread CPU): `full` is every core with 8 threads, `half` is the first 8 logical
CPUs (4 cores) with 4 threads.

Limits: `default` leaves the app's own. `open` raises #547's chat, round, prompt, token, first-wait and next-wait limits
so far that they cannot trigger, to see how long the answer needs. 1.1.20 has none of these, so there the two sets differ
only in the questions asked.

Questions asked (text in `bench_one.py`), through `assistant.chat()`, so search, prompt building and the runner are the
app's own:

- `default`: a short question (includes the model load), a long first-aid question, Stop 5 s into reading a third
  question, then the short question again.
- `open`: the long question (includes the model load), then a follow-up. The follow-up carries only the first 300
  characters of the first answer.

Timings are taken around the app's model load and model call, and the token counts and reading and writing times are the
runner's own, so both versions report the same figures.

The Stop figure is the time from the benchmark telling `assistant.chat()` to stop until it returns. In the app, 1.1.20
learns of Stop only when writing to the page fails, and it writes nothing while the model reads the question, so the real
wait there can be longer. #547 sends pings during that time.

A memory guard kills the runner when committed memory passes 97% of the commit limit, RAM plus page file
(`--max-commit-pct`; outside Windows, the share of RAM and swap in use), and the result file says so. It used to go by
free memory, which Windows keeps near 0.3 GB during a 26B run on 32 GB by trimming the model's file-mapped pages.
The 2026-11-29 #547 run below used that older guard.

## #547 run of 2026-11-29

`ec68630` (its `llm_local.py`, `assistant.py` and `packaging/llm` are the same at `6ed920e`), runner built from that
source with llama.cpp b12032. Ryzen 7 5800X3D, 32 GB, Windows 10, nothing else running. These runs used an earlier
version of the scripts that read the same figures from #547's own phase events.

Shipped model, Gemma 4 26B A4B, turns that finished (seconds):

| cores | limits | question | prompt tokens | reading it | writing (tokens) | whole turn |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | default | short, model loaded | 7,299 | 163 | 41 (307) | 205 |
| 8 | open | long, includes load | 4,717 | 118 | 127 (937) | 254 |
| 4 | default | short, includes load | 7,299 | 219 | 51 (344) | 278 |
| 4 | default | short, model loaded | 7,299 | 210 | 41 (301) | 251 |
| 4 | open | long, includes load | 4,717 | 137 | 118 (915) | 264 |

- The runner reported 7.0 to 7.7 s to load the model. A load from a cold disk was **not** measured.
- Stop during prompt reading ended the turn 0.05 s (8 cores) and 0.12 s (4 cores) after it was pressed.
- Five other 26B turns did not finish; each matches a memory guard kill. The runner held about 24 GB.
- E2B and E4B rows are in `results-2026-11-29.md`. They needed the unchecked-model part of the patch.

## Limits of these numbers

- One computer with a fast desktop CPU, one run of each combination.
- Prompt size depends on the library installed, and on the version: in a smoke test with E2B, 1.1.20 built 6,126 tokens
  for the short question and `ec68630` 7,295. Compare tokens per second, not only whole turns.
- Later runs of the shipped 26B on 1.1.20 and on #547 at `728fa07`, with every turn finished, are in
  `results-2026-11-29-26b.md`.

| model | cores | limits | turn | total s | ended | prompt tokens | read question s | wrote s | tokens out | Stop to end s | runner kept | runner peak GB | min free GB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 26B-A4B | 8 (8 thr) | default | short (includes model load) | 179.1 | error (runner_exit) [incomplete: interrupted] |  | 0 | 0 |  |  | — | 24.03 | 0.3 |
| 26B-A4B | 8 (8 thr) | default | long | 205.5 | error (runner_exit) [incomplete: interrupted] |  | 0 | 0 |  |  | — | 24.02 | 0.3 |
| 26B-A4B | 8 (8 thr) | default | stop 5 s into reading the question | 13.4 | stopped | 5552 | 5 | 0 |  | 0.05 | — | 19.69 | 0.3 |
| 26B-A4B | 8 (8 thr) | default | next question after the stop | 204.8 | done | 7299 | 163 | 41 | 307 |  | yes | 24.16 | 0.3 |
| 26B-A4B | 8 (8 thr) | default | MEMORY ABORT: runner killed, free memory under the floor | | | | | | | | | | |
| 26B-A4B | 8 (8 thr) | open | long, no limits (includes model load) | 254.4 | done | 4717 | 118 | 127 | 937 |  | — | 24.11 | 0.4 |
| 26B-A4B | 8 (8 thr) | open | follow-up, no limits | 97.2 | error (runner_exit) |  | 0 | 0 |  |  | no | 24.26 | 0.3 |
| 26B-A4B | 8 (8 thr) | open | MEMORY ABORT: runner killed, free memory under the floor | | | | | | | | | | |
| 26B-A4B | 4 (4 thr) | default | short (includes model load) | 278.0 | done | 7299 | 219 | 51 | 344 |  | — | 24.24 | 0.31 |
| 26B-A4B | 4 (4 thr) | default | long | 15.7 | error (runner_exit) |  | 0 | 0 |  |  | no | 24.26 | 0.3 |
| 26B-A4B | 4 (4 thr) | default | stop 5 s into reading the question | 13.6 | stopped | 5552 | 5 | 0 |  | 0.12 | — | 19.0 | 0.3 |
| 26B-A4B | 4 (4 thr) | default | next question after the stop | 251.1 | done | 7299 | 210 | 41 | 301 |  | yes | 24.24 | 0.3 |
| 26B-A4B | 4 (4 thr) | default | MEMORY ABORT: runner killed, free memory under the floor | | | | | | | | | | |
| 26B-A4B | 4 (4 thr) | open | long, no limits (includes model load) | 264.0 | done | 4717 | 137 | 118 | 915 |  | — | 24.13 | 0.42 |
| 26B-A4B | 4 (4 thr) | open | follow-up, no limits | 197.8 | error (runner_exit) [incomplete: interrupted] |  | 0 | 0 |  |  | no | 24.26 | 0.3 |
| 26B-A4B | 4 (4 thr) | open | MEMORY ABORT: runner killed, free memory under the floor | | | | | | | | | | |
| E2B | 8 (8 thr) | default | short (includes model load) | 76.7 | done | 7295 | 50 | 17 | 284 |  | — | 2.77 | 21.31 |
| E2B | 8 (8 thr) | default | long | 69.0 | error (invalid_citations) | 4713 | 22 | 46 | 824 |  | yes | 2.77 | 21.31 |
| E2B | 8 (8 thr) | default | stop 5 s into reading the question | 6.0 | stopped | 5548 | 5 | 0 |  | 0.02 | yes | 2.77 | 21.31 |
| E2B | 8 (8 thr) | default | next question after the stop | 63.7 | done | 7295 | 44 | 19 | 325 |  | yes | 2.77 | 21.31 |
| E2B | 8 (8 thr) | open | long, no limits (includes model load) | 77.5 | done | 4713 | 26 | 49 | 869 |  | — | 2.76 | 21.19 |
| E2B | 8 (8 thr) | open | follow-up, no limits | 56.2 | done | 7440 | 40 | 16 | 271 |  | yes | 2.77 | 21.19 |
| E2B | 4 (4 thr) | default | short (includes model load) | 85.5 | done | 7295 | 65 | 19 | 326 |  | — | 2.76 | 21.37 |
| E2B | 4 (4 thr) | default | long | 78.3 | error (invalid_citations) | 4713 | 32 | 46 | 837 |  | yes | 2.77 | 21.36 |
| E2B | 4 (4 thr) | default | stop 5 s into reading the question | 5.6 | stopped | 5548 | 5 | 0 |  | 0.01 | yes | 2.77 | 21.36 |
| E2B | 4 (4 thr) | default | next question after the stop | 84.7 | done | 7295 | 65 | 19 | 339 |  | yes | 2.77 | 21.29 |
| E2B | 4 (4 thr) | open | long, no limits (includes model load) | 84.2 | error (invalid_citations) | 4713 | 39 | 43 | 785 |  | — | 2.76 | 21.25 |
| E2B | 4 (4 thr) | open | follow-up, no limits | 63.9 | done | 7374 | 58 | 5 | 90 |  | yes | 2.77 | 21.24 |
| E4B | 8 (8 thr) | default | short (includes model load) | 143.6 | done | 7295 | 87 | 40 | 360 |  | — | 5.44 | 18.7 |
| E4B | 8 (8 thr) | default | long | 130.8 | done | 4713 | 42 | 89 | 829 |  | yes | 5.44 | 18.69 |
| E4B | 8 (8 thr) | default | stop 5 s into reading the question | 5.6 | stopped | 5548 | 5 | 0 |  | 0.03 | yes | 5.44 | 18.69 |
| E4B | 8 (8 thr) | default | next question after the stop | 118.5 | done | 7295 | 82 | 36 | 323 |  | yes | 5.44 | 18.68 |
| E4B | 8 (8 thr) | open | long, no limits (includes model load) | 139.2 | done | 4713 | 50 | 86 | 802 |  | — | 5.43 | 18.55 |
| E4B | 8 (8 thr) | open | follow-up, no limits | 97.6 | done | 7444 | 73 | 24 | 217 |  | yes | 5.44 | 18.55 |
| E4B | 4 (4 thr) | default | short (includes model load) | 160.1 | done | 7295 | 119 | 38 | 343 |  | — | 5.44 | 18.69 |
| E4B | 4 (4 thr) | default | long | 147.3 | done | 4713 | 60 | 86 | 818 |  | yes | 5.44 | 18.69 |
| E4B | 4 (4 thr) | default | stop 5 s into reading the question | 5.6 | stopped | 5548 | 5 | 0 |  | 0.03 | yes | 5.44 | 18.69 |
| E4B | 4 (4 thr) | default | next question after the stop | 152.5 | done | 7295 | 117 | 35 | 312 |  | yes | 5.44 | 18.69 |
| E4B | 4 (4 thr) | open | long, no limits (includes model load) | 172.7 | done | 4713 | 75 | 94 | 894 |  | — | 5.43 | 18.57 |
| E4B | 4 (4 thr) | open | follow-up, no limits | 134.6 | done | 7444 | 106 | 28 | 249 |  | yes | 5.44 | 18.55 |

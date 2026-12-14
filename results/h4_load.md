# H4: behaviour under load

Question: how do the arms hold up when several users ask at once?

## How it was run

`eval/load_test.py` ran four arms on the locked configuration:
- mono and icm on Claude (`dev_blanskiy_icm-claude-sonnet-5-5`);
- the Genie spaces G1 (hand-built) and G2 (ICM-built).

Each arm ran at 1, 5 and 10 concurrent users. Each level stopped after 2 minutes or 20 test
questions, whichever came first. The questions were a seeded shuffle of the test split
(seed 4), the same order for every arm.

Measured:
- **Throughput** is correct answers per minute of wall time.
- **Errors** are questions that ended without a gradable answer.
- **429 counts:** `http_429` counts every 429 response seen at the HTTP layer, including ones
  the client retried on its own. `final_429` counts questions that still failed with one.
- **Latency** is per question, end to end.

## Results

| Arm | Users | Questions | Correct | Correct / min | Errors | 429 (http / final) | Model calls | p50 s | p95 s | Claude $ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mono | 1 | 20 | 20 | 9.5 | 0 | 0 / 0 | 40 | 6.3 | 7.9 | 0.34 |
| mono | 5 | 20 | 20 | 38.0 | 0 | 0 / 0 | 40 | 6.6 | 8.1 | 0.35 |
| mono | 10 | 20 | 20 | 62.4 | 0 | 0 / 0 | 40 | 7.4 | 8.9 | 0.35 |
| icm | 1 | 8 | 8 | 3.6 | 0 | 0 / 0 | 34 | 15.7 | 23.9 | 0.30 |
| icm | 5 | 20 | 20 | 14.8 | 0 | 0 / 0 | 82 | 17.6 | 22.2 | 0.77 |
| icm | 10 | 20 | 20 | 22.7 | 0 | 0 / 0 | 82 | 18.2 | 22.4 | 0.78 |
| G1 | 1 | 9 | 9 | 4.1 | 0 | 0 / 0 | n/a | 13.0 | 17.6 | 0 |
| G1 | 5 | 20 | 18 | 14.9 | 0 | 0 / 0 | n/a | 17.1 | 20.2 | 0 |
| G1 | 10 | 20 | 18 | 23.3 | 0 | 0 / 0 | n/a | 16.9 | 25.0 | 0 |
| G2 | 1 | 7 | 7 | 3.4 | 0 | 0 / 0 | n/a | 17.3 | 19.4 | 0 |
| G2 | 5 | 20 | 19 | 15.5 | 0 | 0 / 0 | n/a | 15.4 | 19.0 | 0 |
| G2 | 10 | 20 | 19 | 27.5 | 0 | 0 / 0 | n/a | 15.3 | 20.8 | 0 |

- Claude spend for H4 was $2.87 at list price ($2 / $10 per million tokens), within the $8 limit.
- Raw rows: `results/raw/load-*.jsonl`. Summary lines: `results/h4_load_summaries.jsonl.txt`.

Rerun check: G1 at 1 and 5 users overlapped the Addendum B Genie tests, so I reran both levels
on their own. 1 user: 8 questions, 8 correct, 3.6 correct/min, p50 17.4 s, p95 19.4 s.
5 users: 20 questions, 20 correct, 16.0 correct/min, p50 17.5 s, p95 20.8 s. These are close
to the first run (its 1-user median was even lower), so the overlap did not distort the table.
Rerun rows: `results/h4_g1_rerun.txt`.

## What it shows

- **No arm broke at 10 users.** There were no errors and no 429s. From 1 to 10 users, median
  latency rose by 1.1 s for mono and 2.5 s for icm. For G1 it rose 3.9 s against the first 1-user
  run but not against the rerun (17.4 s). It did not rise for G2.
  Throughput grew 5.7 to 8 times, so no arm hit a hard ceiling at this load. At 10 users a
  level lasts only 20-50 s, so ramp-up takes a visible share of it.
- **mono had the highest throughput,** about 2.8 times icm at 10 users (62 against 23 correct per
  minute). It needs about 2 model calls per question; icm needs about 4.1 (plan, build with
  tool turns, review, sometimes a fix). icm's latency is about 2.5 times higher, so each user
  gets fewer answers per minute. This is the same cost-of-stages effect as in the test run.
- **Genie** has latency close to icm's (15-17 s median). G2 was slightly faster and more
  accurate than G1 at 5 and 10 users.
- **The 60 calls/min cap was not hit,** even though icm at 10 users made 82 calls in 53 s (about
  93 calls per minute). No 429 appeared, so the cap is not enforced as a strict 60 per rolling
  minute at this burst size. Under a cap that is enforced, icm would be throttled first: it
  makes about twice as many calls per question as mono, so it reaches any per-call limit at
  half the user count. That effect is real, but it depends on the cap. This run did not
  reach it, so the throughput numbers here are not capped.

## Caveats

- These are small samples: 20 questions per level. At 1 user, icm and the Genie arms finished
  only 7-9 questions in their 2 minutes.
- Accuracy here is a by-product. Use the test run (results/test_summary.md) for accuracy.
- All arms share one serverless warehouse. Its queueing is part of what is measured.

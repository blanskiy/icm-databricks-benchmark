# test split summary

| Arm | Model | Accuracy (95% CI) | Consistency | Avg s | p95 s | Avg tokens (prompt+completion) | Avg calls | $/question | $/correct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mono | gpt-oss-120b | 85.0% (75.0%-93.8%) | 85% | 7.7 | 12.6 | 3,662 + 732 | 2.42 | $0.0010 | $0.0012 |
| mono | Claude Sonnet 5.5 | 100.0% (100.0%-100.0%) | 100% | 5.7 | 8.9 | 4,965 + 712 | 2.01 | $0.0171 | $0.0171 |
| rag | Claude Sonnet 5.5 | 95.0% (88.8%-100.0%) | 95% | 5.6 | 8.7 | 3,566 + 696 | 2.00 | $0.0141 | $0.0148 |
| icm | gpt-oss-120b | 86.2% (77.5%-93.8%) | 78% | 21.5 | 42.3 | 7,258 + 2,047 | 5.60 | $0.0023 | $0.0027 |
| icm | Claude Sonnet 5.5 | 100.0% (100.0%-100.0%) | 100% | 16.4 | 21.8 | 8,435 + 2,126 | 4.05 | $0.0381 | $0.0381 |
| g1 | Genie (managed) | 88.8% (78.8%-96.2%) | 92% | 16.8 | 24.7 | n/a | 1.00 | n/a | n/a |
| g2 | Genie (managed) | 96.2% (91.2%-100.0%) | 92% | 16.4 | 25.2 | n/a | 1.00 | n/a | n/a |

Accuracy CI: 10,000 bootstrap resamples over questions (each question's score is the mean of its repeats).
Consistency: share of questions where both repeats got the same grade.
Seconds: rows over 600s are left out (the runner PC slept mid-call; 1 row each in 4 runs, see 'stalls').
Prices: Claude at Anthropic list price ($2 / $10 per M tokens); gpt-oss-120b estimated from the published
pay-per-token DBU rate (2.143 / 8.571 DBU per M tokens) at $0.07/DBU. Genie: no token data (warehouse cost not included).

- **mono / gpt-oss-120b**: always wrong test-06, test-12, test-18; flaky test-08, test-20, test-32, test-35, test-36, test-39; rows with errors 0; stalls 1; total $0.08
- **mono / Claude Sonnet 5.5**: always wrong none; flaky none; rows with errors 0; stalls 1; total $1.36
- **rag / Claude Sonnet 5.5**: always wrong test-28; flaky test-14, test-36; rows with errors 0; stalls 0; total $1.13
- **icm / gpt-oss-120b**: always wrong test-05; flaky test-08, test-09, test-10, test-19, test-23, test-33, test-34, test-37, test-39; rows with errors 1; stalls 0; total $0.19
- **icm / Claude Sonnet 5.5**: always wrong none; flaky none; rows with errors 0; stalls 0; total $3.05
- **g1 / Genie (managed)**: always wrong test-11, test-35, test-36; flaky test-08, test-13, test-14; rows with errors 0; stalls 1
- **g2 / Genie (managed)**: always wrong none; flaky test-12, test-21, test-38; rows with errors 0; stalls 1

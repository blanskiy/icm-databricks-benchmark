# Addendum D: AMC (Agent Memory Checkpoints) on the benchmark

Question: when an agent's memory folder grows, does AMC keep answers right and cheap,
compared with reading every note, reading only recent notes, or an LLM-rewritten summary?

- `timeline.py`: 200 seeded project notes. 16 notes change, propose or reject a business rule.
  The rest is noise (run logs, standups, access requests, one-off lists that look like rules).
- `questions.py`: the same 20 SQL questions asked after note 25, 50, 100 and 200. Gold SQL
  follows the rules in force at that point. Stale SQL is the same question under older rule
  values, so a stale-memory error can be counted exactly.
- `memory.py`: grows the folder note by note and keeps three memories, rolled up every 10 notes:
  AMC v1.0 (prose checkpoint.md), AMC v1.1 (key-value ledger by topic, checkpoint.md generated),
  and a plain LLM summary. The gate is automatic in this test and is recorded as such.
- `run_gold.py`, `run_amc.py`: gold results, then 7 arms: none, full, window (last 20),
  amc, amc_ledger, amc_topics, summary.

Vendored reference code (MIT, Bruce Lanskiy, github.com/blanskiy/agent-memory-checkpoints):
- `amc10.py`: release v1.0.0 (DOI 10.5281/zenodo.25389434).
- `amc11.py`: v1.1 from PR #3 (branch claude/amc-v1.1), file sha256 prefix 47bac468f13f4767.

## Stress scenario

Set `AMC_SCENARIO=stress` to run the same code on a harder set: 600 notes, 16 rules, 50 rule
events, a 2,000-token memory budget, and 20 questions after note 300 and 600
(`stress_timeline.py`, `stress_questions.py`). Four rules are set early and never touched
again, to test whether a memory keeps old facts through about 50 roll-ups. Output goes to
`notes_stress/`, `data_stress/`, `memory_stress/` and `results/raw/amc-stress-*`.

The notes are synthetic. Results are in `results/addendum_amc.md` once the runs are done.

## Point-in-time test

Can the memory say what a rule was on a past date? 20 questions per scenario ask for a number
under the rules in force on a given date (`pit_questions.py`). `pit_memory.py build` makes a
summary told to keep a dated rule history; `pit_memory.py contexts` writes what each arm reads,
including the AMC history view (every ledger fact with its valid dates, by script).
`run_gold --file pit_questions.jsonl`, then `run_pit.py --arm <arm>`.

## Roll-up cost test (Addendum E)

Same stress timeline, 60 roll-ups. Sonnet 5.5 vs Haiku 5.5, one at a time vs all at once.
`rollup_test.py` uses the Anthropic API (normal and Message Batches). `rollup_databricks.py`
does the same on Databricks: a serving endpoint for the live chain and one `ai_query` statement
for the batch (`python -m addendum.amc.rollup_databricks all --cap 10`). Output goes to
`rollup_test/`. Results: `results/addendum_rollup.md`.

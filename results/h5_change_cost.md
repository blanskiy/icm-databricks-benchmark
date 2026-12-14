# H5: change cost

Two planned rule changes, applied one at a time on their own branches (not merged into main),
then the affected test questions run once per arm against new gold answers.

- **Change 1** (branch `h5-change-1`): the fiscal year starts 1 March (FY N = 1 Mar N-1 to end of Feb N).
  29 of the 40 test questions get a different answer.
- **Change 2** (branch `h5-change-2`): priority accounts move from `c_acctbal > 5000` to `> 7500`.
  4 test questions get a different answer (test-15 to test-18).

New gold: `eval/datasets/build_questions.py --fy-offset 10` / `--priority-min 7500`, run with
`eval/run_gold.py --questions/--out` into `eval/datasets/h5_change_N/` on each branch. Main's gold is unchanged.

## What each change took

| Arm | Change 1: fiscal year | Change 2: priority threshold |
| --- | --- | --- |
| mono, rag, icm (code arms) | 1 file, 2 lines (`icm/reference/metrics.md`); 0 further steps | 1 file, 1 line (`icm/reference/rules.md`); 0 further steps |
| G2 Genie ICM-built | Same 1 file, 2 lines, **plus** 1 generator fix (`genie/icm_built/build.py`, +4/-2 lines), then 1 command (rebuild) | Same 1 file, 1 line, then 1 command (rebuild); no code change |
| G1 Genie hand-built | No source file. 2 manual edits in the UI: find the text in the one instruction block, retype it (2 lines of the block) | 1 manual UI edit (1 line of the block) |

Notes:
- **The code arms' zero extra cost is partly a property of this benchmark.** mono, rag and icm all read
  the same `icm/reference/` files at run time, so one edit reaches all three. A typical non-ICM code agent
  keeps its rules inside its prompt string, which would make it an edit in code, not in a rules file.
  So the ICM change advantage here shows mainly in Genie, and in where the rules live.
- **G2 had a hidden copy of the rule.** After change 1 the rebuilt G2 space contradicted itself: its
  fiscal-year SQL expression used the new offset (10), but its description still said "1 Feb", because
  the generator held a hard-coded copy of that sentence. I fixed the generator on the branch so it reads
  the sentence from metrics.md. This is a real finding: "fix the source" only works if the generator holds
  no copies. The fix is now on main too: under the locked rule it produces a byte-identical space
  (checked after stable ids), so the locked G2 configuration is unchanged.
- **G1 edits are cheap but unchecked.** Two text edits in one block. Nothing ties them to a source file or
  checks that every copy was found. Here there was only one copy; with several hand-built spaces the edit
  repeats per space (see Addendum B).
- The G1 edit is scripted for reproducibility (`genie/hand_built/edit_instruction.py`). It does exactly
  what a person does in the UI: it finds each old string (which must occur exactly once), replaces it,
  and saves.

## Accuracy on the affected questions under the new rule (1 run each)

| Arm | Change 1 (29 questions) | Locked-rule baseline on the same 29 (test, repeat 1) | Change 2 (4 questions) | Baseline (4) |
| --- | --- | --- | --- | --- |
| mono (Claude) | 29/29 | 29/29 | 4/4 | 4/4 |
| rag (Claude) | 27/29 | 27/29 | 4/4 | 4/4 |
| icm (Claude) | 29/29 | 29/29 | 4/4 | 4/4 |
| G1 Genie hand-built | 27/29 | 24/29 | 4/4 | 4/4 |
| G2 Genie ICM-built | 28/29 | 27/29 | 4/4 | 4/4 |

No arm regressed after either change. The remaining misses are the arms' existing patterns:
- rag: test-13 and test-35 subtract the supply cost of returned lines in gross margin.
- G1: test-35 and test-36, the same gross-margin pattern.
- G2: test-11, AOV computed from `orders.o_totalprice` instead of its measure.

None of them is caused by the new rule.

Claude spend for H5: $2.42 at list price (change 1: icm $1.19, mono $0.52, rag $0.45; change 2: icm $0.15, mono $0.06, rag $0.05).

## Cleanup

After each change I restored both Genie spaces from main (`genie/hand_built/build.py`,
`genie/icm_built/build.py`). The exported `space.json` files are byte-identical to main's, so the spaces
are back on the locked configuration. Raw rows: `results/raw/*-test-h5c1-*` and `*-test-h5c2-*` on the
change branches.

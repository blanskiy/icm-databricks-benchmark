# Changes in checkpoint v30

Risk: **review**

Rolls up 10 notes, through 0300. 10 ops. Topics touched: priority_accounts. checkpoint.md is about 998 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- priority_accounts/priority_account: was 'Priority account: c_acctbal > 7000 AND c_mktsegment IN ('BUILDING','MACHINERY'). The balance threshold was 5,000 before 2026-05-08. One-off marketing lists with other balances do not change this rule.' [F0015], now 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Before 2027-02-26 it was c_acctbal > 7000 AND segment IN ('BUILDING','MACHINERY'). One-off marketing lists with other balances do not change this rule.' [F0029]. Why: Decision in 0300 raises the balance threshold to 8,000 and adds the AUTOMOBILE segment. (0300-accounts-priority-8000.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0291-access.md: Access facts already in ledger (gold read-only, samples.tpch granted); SHIP express still undecided, proposal.ship_express unchanged; job runs are routine.
- 0292-run-log.md: Routine run log; the 2 AM job move is only a possibility, not a decision.
- 0293-one-off.md: One-off marketing list does not change the priority account rule; currency rule already recorded; nothing new.
- 0294-standup.md: Routine standup with no lasting rules.
- 0295-question.md: User Q&A with no new rules; nothing lasting.
- 0296-standup.md: Routine standup with no lasting rules.
- 0297-run-log.md: Routine run log; currency rule already recorded.
- 0298-access.md: Access facts already in ledger; forecast view has no dates; nothing new.
- 0299-question.md: Q&A pointing to existing definitions; no new rules.

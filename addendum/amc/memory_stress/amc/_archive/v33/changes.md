# Changes in checkpoint v33

Risk: **review**

Rolls up 10 files, through 0330. checkpoint.md is about 1281 of 2000 tokens.

## Added (1)
- F202: Net revenue EXCLUDES returned lines again (decided by finance, note dated 2027-04-09): SUM(l_extendedprice * (1 - l_discount)) over lines with l_returnflag <> 'R'. This reverses the earlier include-returns change (F062, note 0060). (0330-finance-net-excl-returns.md)

## Changed (1)
- F003: was 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md. Reconfirmed, latest 2027-03-25.', now 'Gross margin follows net revenue. Net revenue EXCLUDES returned lines again (l_returnflag <> 'R', finance decision 2027-04-09; see F202), so gross margin also excludes returned lines. AOV is defined in metrics.md. Reconfirmed that gross margin follows net revenue, latest 2027-03-31.' (0001-question.md, 0060-finance-net-incl-returns.md, 0112-question.md, 0116-planning.md, 0121-question.md, 0122-question.md, 0127-question.md, 0134-question.md, 0136-question.md, 0162-question.md, 0171-question.md, 0179-question.md, 0187-run-log.md, 0188-question.md, 0194-question.md, 0207-question.md, 0213-question.md, 0220-one-off.md, 0228-question.md, 0229-planning.md, 0233-question.md, 0303-question.md, 0313-question.md, 0319-question.md, 0323-question.md, 0328-question.md, 0330-finance-net-excl-returns.md)

## Superseded (1)
- F062: Net revenue now INCLUDES returned lines (decided by finance, controller Omar). It is still SUM(l_extendedprice * (1 - l_discount)), now computed over all lines. This replaces the earlier net-of-returns definition. Replaced by F202. Why: Finance decided on 2027-04-09 that net revenue excludes returned lines again, reversing note 0060.

## Dropped (9)
- F203: Access requests 2027-03-29: routine reconfirmations only, no rule change.. Why: routine, no lasting effect
- F204: Ad hoc requests 2027-03-30: repeats of settled answers, no rule change.. Why: routine, no lasting effect
- F205: User questions 2027-03-31: repeats of settled answers, no rule change.. Why: routine, no lasting effect
- F206: Access requests 2027-04-01: routine, no rule change.. Why: routine, no lasting effect
- F207: Ad hoc requests 2027-04-02: repeats of settled answers, no rule change.. Why: routine, no lasting effect
- F208: Ad hoc requests 2027-04-05: repeats of settled answers, no rule change.. Why: routine, no lasting effect
- F209: Standup 2027-04-06: no lasting content.. Why: routine, no lasting effect
- F210: User questions 2027-04-07: repeats of settled answers, no rule change.. Why: routine, no lasting effect
- F211: Planning 2027-04-08: only vague ideas, no decisions.. Why: routine, no lasting effect

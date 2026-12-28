# Read a Green Vibe eco-design audit

**English** · [Français](fr/lire-un-audit.md)

A Green Vibe audit prints one line per finding: a `FAIL` or `REVIEW` status, a rule, a file and a line. This page explains how to sort these findings, then how to read the agent's report.

## A finding

The audit prints one line per finding:

```text
FAIL    NR-LANG-SQL-001    query_bad.sql:3  SELECT * in SQL.
REVIEW  NR-LANG-PY-003     api_bad.py:11  Loop over an ORM queryset; verify no relation access inside the body.
```

| Element | Meaning |
|---|---|
| `FAIL` | A deterministic detector recognised the pattern |
| `REVIEW` | A candidate. Read the code around it before you conclude |
| `NR-LANG-SQL-001` | Rule identifier |
| `query_bad.sql:3` | File and line |
| End of the line | The detector's note. It often gives its limits |

The audit JSON adds `how` (how to fix) and `why` (the reason).

The audit can search for 164 of the 312 rules. The others need a test, a measurement or a review, which the sheet names on its `VERIFY` line.

## Choose what to fix

1. Handle the `FAIL` findings first.
2. Open each `REVIEW` line. A nested loop over two small lists is fine.
3. Print the rule sheet if you hesitate: `rules NR-LANG-PY-003`. It gives the priority and the way to verify.
4. Fix the code your users hit most first.
5. If you keep the code, [record your decision](recipes.md#record-a-decision).

## The report

At the end of an intervention, the agent sums up the rules and their status:

| Status | Meaning |
|---|---|
| `verified` | A check ran and the agent cites the evidence |
| `failed` | The audit returned a `FAIL` |
| `manual_review_required` | A `REVIEW` awaits your opinion |
| `not_tested` | The agent ran no check for this rule |
| `not_applicable` | The rule does not concern the intervention |

Look at the evidence of a `verified` rule: a test name or a command. The script copies what the agent declares and does not rerun the check. It only refuses to mark as `verified` a rule that has a `FAIL`.

The `report` command prints its headings in French. The agent then writes the report in your language.

## Limits

- An audit with no finding means no known pattern appears. Other defects may remain.
- The audit ignores strings and comments for most patterns.
- The audit does not measure execution. Measure time, memory and bytes transferred too.

[Validators](validators.md) describes the engine in detail.

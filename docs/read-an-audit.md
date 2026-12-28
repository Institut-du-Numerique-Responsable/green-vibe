# Read a Green Vibe eco-design audit

**English** · [Français](fr/lire-un-audit.md)

A Green Vibe audit prints one line for each defect it spots. `FAIL` marks a pattern recognised with certainty, `REVIEW` a passage to read before you draw a conclusion. Each line also gives the rule, the file and the line number, which is usually enough to open the code and decide whether it needs fixing.

## A finding

```text
FAIL    NR-LANG-SQL-001    query_bad.sql:3  SELECT * in SQL.
REVIEW  NR-LANG-PY-003     api_bad.py:11  Loop over an ORM queryset; verify no relation access inside the body.
```

| Element | Meaning |
|---|---|
| `FAIL` | A deterministic detector recognised the pattern |
| `REVIEW` | It looks like a defect, but only the surrounding code can tell |
| `NR-LANG-SQL-001` | Rule identifier |
| `query_bad.sql:3` | File and line |
| End of the line | The detector's note, which often gives its limits |

If you need more, the JSON the audit produces explains how to fix the problem (`how`) and why the rule exists (`why`).

The audit can search for 164 of the 312 rules. The others cannot be told from reading code: they call for a test, a measurement or a review, named on the `VERIFY` line of the sheet.

## Choose what to fix

Start with the `FAIL` findings, which leave little room for doubt, then open the `REVIEW` lines. The audit flags every nested loop it sees, for instance, even though looping over two small lists does no harm. When in doubt, `rules NR-LANG-PY-003` prints the rule sheet, with its priority and how to verify it.

Among the real problems, deal first with those in the code your users hit most. An oversized query on the home page matters more than the same one in a script that runs once a year.

If you keep the code as it is on purpose, [record your decision](recipes.md#record-a-decision). The finding won't come back in the next audit, and your colleagues will know why.

## The agent's report

At the end of a change, the agent goes back over the rules and gives each one a status:

| Status | Meaning |
|---|---|
| `verified` | A check ran and the agent cites the evidence |
| `failed` | The audit returned a `FAIL` |
| `manual_review_required` | A `REVIEW` awaits your opinion |
| `not_tested` | The agent ran no check for this rule |
| `not_applicable` | The rule does not concern the intervention |

When a rule is `verified`, look at the evidence cited, which should be a test name or a command. The script copies what the agent declares and does not rerun the check for it. The one safeguard is that it refuses this status to a rule that still has a `FAIL`.

The `report` command prints its headings in French. The agent then writes the report in your language.

## What an empty audit does not tell you

No findings means that no known pattern appears in the code. Other defects may remain, all the more so because the audit ignores strings and comments for most patterns.

Nor does the audit run your application. To find out what it costs, measure time, memory and bytes transferred as well. [Validators](validators.md) describes how the engine works.

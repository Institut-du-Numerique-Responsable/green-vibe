# Use Green Vibe: from the request to the report

**English** · [Français](fr/utilisation.md)

For each change, Green Vibe looks at the files involved and picks the relevant rules, and Mistral Vibe applies them as it writes the code. An audit then checks the result, and a report tells you what was done, verified or left open. The agent runs all of this for you.

```text
Request -> Context analysis -> Rule selection -> Application
        -> Verification -> Normalised results -> Teaching report
```

The commands below are the ones the agent uses. They are worth knowing if you want to check its work or run them yourself.

## 1. Select the rules

Loading 312 rules to change one SQL query would make no sense. So `select` looks at the files in the task and keeps only what applies to them:

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" select src/ --family ai
```

It returns JSON: the languages detected, the project markers, the families kept and the rule IDs.

Some families join every selection because they hold for any code: strategy, service, architecture, measure and algorithms. The frontend, backend, data, api and infra families are added only when the context calls for them. The 25 `NR-USAGE-*` rules, on using Vibe, and the 30 `NR-TOK-*` rules, on token sobriety, are never selected automatically, since they are about the conversation and not the files.

To read one rule or a whole family:

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004
python3 "$GV/validators/green-vibe" rules usage
python3 "$GV/validators/green-vibe" rules tokens
```

Each sheet states the rule (`what`), the reason for it (`why`), how to apply it (`how`) and how to check it (`verify`). It also gives its limits (`limits`), its priority (`priority`), its scope (`applies`), its provenance (`origin`, INR and the frameworks) and, where there is one, the related RGESN criterion (`rgesn`).

## 2. Apply

The model applies the selected rules as it writes, within three safeguards:

- a rule never comes before security, correctness, resilience or accessibility;
- it does not optimise without profiling (NR-ALGO-001);
- if a rule conflicts with a decision you have made, it states the trade-off in one sentence, then delivers what you decided.

## 3. Verify

The audit runs on the changed files:

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Each finding gives the rule, the file and line, a note on the limits of the detector and how to fix the problem (`how`). It also has a status: `FAIL` when a deterministic detector recognised the defect with high confidence, `REVIEW` when someone has to read the context to decide.

Not every rule can be checked this way. Rules about a way of working (`automation: none`) need a test, a measurement or a review, which their `verify` field names. Until that check has been run, their status stays `not_tested`. Only an actual run can make it `verified`.

### Decision register and ignore list

A project may have good reasons to depart from a rule. So that the same finding does not come back with every audit, Green Vibe reads two files from the project root by default.

`.green-vibe/decisions.md` holds your trade-offs, one per line, in the form `NR-XXX  path/to/file  ACCEPTED|TODO  reason`. `ACCEPTED` hides the rule for that file only, and the audit JSON counts these findings in `hidden_by_decisions`. `TODO` leaves them visible, because a debt you accept is still a debt.

`.green-vibe/ignore` holds `grep -E` patterns for paths to skip, such as test suites or rule catalogs. The filter applies after directories are expanded.

To use other locations, pass `--decisions <path>` and `--ignore <path>`, or set the `GREEN_VIBE_DECISIONS` and `GREEN_VIBE_IGNORE` variables.

### Score

The score gives the density of findings for a whole folder:

```bash
python3 "$GV/validators/green-vibe" score src/              # human-readable
python3 "$GV/validators/green-vibe" score src/ --json       # historisable
```

Each finding is weighted by its priority (high=3, medium=2, low=1), and the total is divided by 1000 lines of code scanned. The figure counts known patterns, not joules. Use it to compare a project with itself over time; aiming for zero would be meaningless.

### Lean mode

Once you know the rules, you can trim the output with `GREEN_VIBE_LEAN`. Values are comma-separated and case-insensitive. Detection stays active in every case.

| Value | Effect |
|---|---|
| `report` | The report fits on one line |
| `audit` | The hook that follows each write prints nothing |
| `all` or `1` | Both |

## 4. Write the teaching report

The report brings together the audit results, the selected rules and the checks that were really run:

```bash
python3 "$GV/validators/green-vibe" report \
  --audit /tmp/gv-audit.json \
  --selected NR-DATA-001 NR-DATA-002 ... \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Cursor pagination on /orders" \
  --mode pedagogique
```

Each rule gets one of these statuses:

| Status | Meaning |
|---|---|
| `verified` | The rule's own check ran and passed |
| `failed` | The violation is confirmed |
| `manual_review_required` | A candidate still has to be settled in context |
| `not_tested` | The rule was applied, but no check was run |
| `not_applicable` | The rule is out of scope, and the report says why |

It only cites rules that were selected, applied or verified during the change, and it reports an environmental gain only alongside its measurement.

### The three modes

The mode sets the level of detail. **Discret** suits small changes: the rules, their status and one takeaway. **Pedagogique**, the default, adds the actions, the reasons behind them, the checks and the lessons. **Audit** shows everything: each rule evaluated, its provenance, the RGESN references, the evidence, the limits and the trade-offs.

### Token sobriety block

When a task has run tools or changed files, the agent ends the report with a "Sobriété des tokens" block (NR-TOK-030). It lists the NR-TOK rules applied, the optimisations, the tests run, the limits and the figures Vibe provides: input, output and cache tokens, and number of calls.

If a figure is missing, the agent writes "non disponible" (unavailable) and does not make one up. It gives a percentage saving only against a comparable baseline. A plain question gets no block.

## Full example

The scenario in [evals/README.md](../evals/README.md) runs selection, audit and report on the files in `tests/fixtures/`. You can replay it on your machine.

# Use Green Vibe: from the request to the report

**English** · [Français](fr/utilisation.md)

Green Vibe follows the same pipeline for every change.

```text
Request -> Context analysis -> Rule selection -> Application
        -> Verification -> Normalised results -> Teaching report
```

## 1. Select the rules

Run the selection on the files the task touches:

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" select src/ --family ai
```

The JSON output lists the detected scopes (languages), project markers,
selected families, and rule IDs. The always-on families (strategy, service,
architecture, measure, and algorithms) join every selection. The frontend,
backend, data, api, and infra families turn on only when the context calls
for them. The 25 `NR-USAGE-*` rules (use of Vibe itself) and the 30
`NR-TOK-*` token sobriety rules are never selected automatically: they
concern the conversation, not the files.

Show a compact view of a rule or a family:

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004
python3 "$GV/validators/green-vibe" rules usage
python3 "$GV/validators/green-vibe" rules tokens
```

Each sheet carries `what` (the rule), `why` (the teaching rationale), `how`
(how to apply it), `verify` (how to check it), `limits`, `priority`,
`applies`, `origin` (provenance: INR and referentials), and `rgesn` (the
related criterion, when one applies).

## 2. Apply

The model applies the selected rules while it writes the code. Three
principles guide it:

- a Sustainable IT rule never trades away security, correctness, resilience,
  or accessibility
- no optimisation without profiling (NR-ALGO-001)
- when a rule conflicts with an explicit user decision, the model states the
  trade-off in one sentence, then delivers what the user decided

## 3. Verify

Run the audit on the changed files:

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Each finding carries the rule, `FAIL` (deterministic detector, high
confidence) or `REVIEW` (a candidate the context must settle), file:line, a
note (the detector's limits), and `how` (how to fix it).

Rules with `automation: none` (process rules) are checked by the test,
measurement, or review named in their `verify` field. Until that check runs,
the status stays `not_tested`; `verified` requires an execution.

### Decision register and ignore list

The audit reads two files from the project root by default:

- `.green-vibe/decisions.md`: settled trade-offs, one per line:
  `NR-XXX  path/to/file  ACCEPTED|TODO  reason`. `ACCEPTED` silences the rule
  for that file only; the audit JSON reports `hidden_by_decisions`. `TODO`
  stays visible: a debt taken on deliberately is not an exemption.
- `.green-vibe/ignore`: grep -E path patterns excluded from the scan
  (test suites, rule catalogs). Matching is applied after directory expansion.

Override with `--decisions <path>` / `--ignore <path>` or the
`GREEN_VIBE_DECISIONS` / `GREEN_VIBE_IGNORE` environment variables.

### Score

For a weighted density over a whole tree:

```bash
python3 "$GV/validators/green-vibe" score src/              # human-readable
python3 "$GV/validators/green-vibe" score src/ --json       # historisable
```

Findings are weighted by rule priority (high=3, medium=2, low=1) and
reported as a density per 1000 lines of code scanned. A score counts known
patterns, not joules: compare runs over time, never to zero.

### Lean mode

`GREEN_VIBE_LEAN` cuts verbose output (comma-separated, case-insensitive):

| Value | Effect |
|---|---|
| `report` | the bilan prints a one-line summary instead of the full report |
| `audit` | the post-edit hook sends nothing |
| `all` or `1` | both of the above |

Detection and findings stay active in every mode.

## 4. Write the teaching report

Build the normalised results and the report:

```bash
python3 "$GV/validators/green-vibe" report \
  --audit /tmp/gv-audit.json \
  --selected NR-DATA-001 NR-DATA-002 ... \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Cursor pagination on /orders" \
  --mode pedagogique
```

The report uses these normalised statuses:

| Status | Meaning |
|---|---|
| `verified` | the rule's own check ran and passed |
| `failed` | confirmed violation |
| `manual_review_required` | candidate the context must settle |
| `not_tested` | applied, but no check ran |
| `not_applicable` | out of scope, with a reason |

### The three modes

The mode sets the report's level of detail.

- **discret**: rules, statuses, and one takeaway (small changes)
- **pedagogique** (default): rules, actions, rationale, checks, and lessons
- **audit**: every evaluated rule, provenance, RGESN references, evidence,
  limits, and trade-offs

The report cites the rules selected, applied, and verified during the change.
It reports an environmental gain only with its measurement.

### Token sobriety block

After any task that ran tools or changed files, the agent adds a
"Sobriété des tokens" block to the report (NR-TOK-030): the NR-TOK rules
applied, the optimizations, the measures Vibe reported (input, output and
cache tokens, calls) or "non disponible", the tests run, and the limits. It
never invents a metric and gives a saving percentage only against a
comparable baseline. A plain question gets no block.

## Full example

See [evals/README.md](../evals/README.md) for the end-to-end demo scenario
(selection, audit, report) you can replay on `tests/fixtures/`.

# The Green Vibe validators: CLI, audit engine and hook

**English** · [Français](fr/validateurs.md)

The Green Vibe validators are a command-line tool written in Python with no dependencies. It selects the rules, audits the files, computes the score and produces the report, whether the call comes from Vibe or from your own terminal. This page is the reference for its commands and its engine.

## Commands

Everything goes through `validators/green-vibe`, which needs no installation.

| Command | Role |
|---|---|
| `select <paths> [--family f]` | Analyses the context, then returns the families and rules selected |
| `rules <filter>` | Prints the sheets in compact form (what/why/how/verify/auto/origin) |
| `audit <paths> [--decisions f] [--ignore f]` | Audits the files and returns `FAIL` or `REVIEW` findings per file:line, taking the decision register and the ignore list into account |
| `score <paths> [--json] [--decisions f] [--ignore f]` | Computes the weighted density of findings per 1000 lines of code |
| `report --audit f [--selected ids] [--verified R=evidence] [--mode m]` | Produces the normalised results and the teaching report |
| `index [--out f]` | Regenerates `rules/index.json` (or `f`) |
| `stats` | Prints the catalog statistics |

JSON goes to stdout. `audit` also summarises each finding on stderr, so you can read the results while redirecting the JSON to a file. Commands exit with code 0, findings or not, because the audit informs and does not block. Only a mistyped command, with an unknown option for instance, returns code 2.

A few options need explaining:

- `--root DIR` goes before the subcommand and sets the Green Vibe root, detected automatically by default. `stats` ignores this option.
- `select --family f` can be repeated: `--family ai --family infra`.
- `rules` filters on part of the ID or family (`rules data`, `rules NR-DATA-004`). With no argument, it lists the whole catalog.
- `report --selected` expects **separate** IDs: `--selected NR-A NR-B`. In quotes, `"NR-A NR-B"` would be read as a single ID. Without this option, the report covers the rules that have at least one finding.
- `report --json` returns the full report (results, findings and report text) instead of the text alone.

The `GREEN_VIBE_LEAN` variable trims the output without affecting detection: `report` cuts the report to one line, `audit` silences the hook, and `all` or `1` do both.

## Audit engine

The audit runs in four steps.

1. **Enumeration.** It keeps the files covered by the 25 catalogs (Python, JS/TS, Java, Go, Rust, PHP, Ruby, C#, Kotlin, Swift, C/C++, Scala, Julia, Nim, Zig, SQL, HTML/CSS, shell, Vue, Svelte, Astro…) and leaves out the usual folders (`.git`, `node_modules`, `dist`, `__pycache__`...).
2. **Masking.** Strings and comments are replaced by spaces, with positions preserved, so a bad example quoted in a docstring triggers nothing. The shebang of shell scripts is kept.
3. **Matching.** Each rule's regular expressions, compiled once, apply according to the file type (`scope`). The `exclude_file` guard (masked text) and the `exclude_import` and `require_file` guards (raw text) rule out cases already handled, and `in_loop` keeps only what sits inside a loop body, going by indentation. Two checks don't lend themselves to a regular expression and are written in code: nested loops, and `set -euo pipefail` at the top of a script.
4. **Statuses.** A deterministic detector (`automation: full`) gives a `FAIL`. All the others, including the detectors written in code, give a `REVIEW`. Each finding carries the `note` that describes the limits of the detector.

## Decision register and ignore list

By default, `audit` and `score` read two files from the working directory.

`.green-vibe/decisions.md` holds one decision per line, in the form `NR-XXX  path/to/file  ACCEPTED|TODO  reason`. `ACCEPTED` hides the finding for that rule and file only; `TODO` keeps it visible. When findings were hidden, the audit JSON gives their number (`hidden_by_decisions`) and the path of the register.

`.green-vibe/ignore` holds one `grep -E` pattern per line. Matching files are excluded after directories are expanded, which suits test suites and rule catalogs.

The `--decisions` and `--ignore` options, or the `GREEN_VIBE_DECISIONS` and `GREEN_VIBE_IGNORE` variables, point to other locations.

## Score

`score <paths>` weights each finding by the priority of its rule (high=3, medium=2, low=1) and divides the total by 1000 lines of code scanned. With `--json` it fits on one line, which is handy for keeping a history.

The score counts known patterns, not joules. Compare it from one run to the next, never to zero, and set it against a real runtime measurement.

## Normalised statuses (report)

| Status | Assigned when |
|---|---|
| `verified` | The rule was passed through `--verified RULE=evidence` and no `FAIL` finding targets it. A bare declaration is not enough |
| `failed` | A `FAIL` finding is confirmed |
| `manual_review_required` | A `REVIEW` finding still has to be settled |
| `not_tested` | The rule applies, but no check was run |
| `not_applicable` | The rule is outside the scope of the change, with the reason |

So that a result can be traced later, the report keeps each rule's ID and version, its status, the check method (`verify.method`), the evidence (file:line or test), the limits (`limits`) and a timestamp. The raw findings stay in the `findings` field of the JSON.

## Post-edit hook

The `ai.mistral.vibe/hooks.toml` file declares a `post_tool` hook on `write_file|edit`. After each write, Vibe runs `post_edit.py` with the added content. The hook audits only that passage, not the whole file, and passes the candidates to the model through `additional_context`.

It stays silent when there is nothing to report, lets the write through if it hits an error (fail-open) and times out after 20 s. To turn it off, delete `hooks.toml` from the installed copy; to silence it only, set `GREEN_VIBE_LEAN=audit`.

## Documented limits

The static audit produces **candidates**. Even a `FAIL` confirms that a pattern is present, with no guarantee that the code is a problem in your context.

Masking avoids false positives, but it also hides patterns that sit inside literals. This is a deliberate choice. Detection of SQL built by concatenation, for example, relies on how the string is put together and not on its content; it gives a `REVIEW`.

Finally, the validators make no environmental measurement. Time, memory and bytes are measured in the tests of the audited project.

## Module layout

```
validators/green_vibe/
├── cli.py         argparse dispatch: select, rules, audit, score, report, index, stats
├── rules.py       loads rules/core/*.json, rules/lang/*.json, usage.json, tokens.json
├── context.py     file enumeration, EXT_SCOPES mapping, framework detection, family selection
├── audit.py       masking per language, regex compilation, file guards, special detectors,
│                  audit_files(paths, rules, ignore_patterns), audit_text(text, filename, rules)
├── decisions.py   load_decisions(path) -> {(rule, file): status}
│                  load_ignore_patterns(path) -> [re.Pattern]
│                  filter_findings(findings, decisions) -> (kept, hidden_count)
└── report.py      results_from_audit, mark_verified, bilan (with lean_on("report")), render_report
```

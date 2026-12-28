# The Green Vibe eco-design rule catalog

**English** · [Français](fr/regles.md)

The Green Vibe catalog holds 312 Sustainable IT rules, written in JSON and grouped by family, language or usage. This reference page describes what it contains, the fields of a rule sheet, the principles that govern how it evolves and the details you need to add a language rule.

## Content

- **13 cross-cutting families** (`rules/core/`): strategy, service, architecture, ux, content, frontend, backend, data, api, infra, algo, ai and measure. They cover the 9 RGESN 2024 families.
- **25 language and framework catalogs** (`rules/lang/`):
  - languages: python, javascript (JS/TS), java, sql, html-css, shell, go, rust, php, ruby, csharp, kotlin, swift, c, cpp, scala, julia, nim and zig
  - frameworks: react, vue, angular, svelte, solid and astro. They share the JS/TS extensions, so `select` recognises them by file name or imports, as the extension alone is not enough.
- **25 usage practices** (`rules/usage.json`) for using Vibe in a lean, reliable and ethical way: brief, context, `/compact`, `/branch`, `/rewind`, model choice, subagents, bounded headless runs, least privilege, AGENTS.md, skills and inclusive content.
- **30 token sobriety rules** (`rules/tokens.json`, NR-TOK-001 to 030): replies, context, operations, model choice, quality and measurement.

The last two sets are about the conversation and are never selected automatically. Print them with `rules usage` and `rules tokens`.

## Rule sheet schema

| Field | Content |
|---|---|
| `id`, `title` | Stable NR-* identifier and title |
| `what` | The rule, imperative, one sentence |
| `why` | The rationale (teaching material for the report) |
| `how` | How to apply it |
| `detect` | `automation`: `full` / `partial` / `special` / `none`, plus `patterns` (regex + `scope`, optional guards `exclude_file` / `exclude_import` / `require_file`, options `in_loop` and `text`) or `detector` |
| `verify` | `method` (static/test/measure/review) + `how`: the rule's own check |
| `limits` | Known limits, shown with the results |
| `priority` | high / medium / low |
| `level` | NR-TOK only: mandatory / recommended / conditional (INR priority) |
| `applies` | Scopes it applies to |
| `origin` | Provenance: `INR`, then the related referentials (`RGESN 7.1`, `RGAA 4.1 criterion 10.7`, `WCAG 2.2 SC 2.4.7`…) |
| `rgesn` | Related RGESN criterion when one applies (otherwise null) |
| `see` | Related rules and references |

NR-* identifiers belong to Green Vibe and do not match official criterion numbers. For those, look at `rgesn` and `origin`.

## Governance

**Provenance.** Each sheet carries `INR` and the frameworks it applies (RGESN, RGAA, WCAG…). It cites a framework only if it does apply the criterion.

**Validation.** INR validates the sheets. An external contribution starts as a draft and joins the catalog after review and validation.

**Versions.** Each catalog has its own version, at the top of the file, and so does the plugin (`VERSION`, `plugin.json`). Under SemVer, fixing a sheet bumps the patch, adding a rule bumps the minor version and changing the schema bumps the major one. `CHANGELOG.md` records the changes.

**Contradictions.** When two rules diverge, we don't merge them silently: the sheet takes a position and records the divergence in `limits`.

**Deprecation.** A dropped rule stays in the catalog with `status: deprecated` (once that field is introduced) or leaves it with a `CHANGELOG` entry. Its ID is never reused.

## Add a rule (language scope)

[Write a rule](write-a-rule.md) shows a complete example. These are the technical points it leaves out.

1. Write the sheet in `rules/lang/<language>.json`, with every field. A new language also needs its extension in `EXT_SCOPES`, its masking in `audit.mask_text` and its family in `context._lang_family_scopes` (or `FRAMEWORK_FAMILIES` for a framework).
2. If the rule can be automated, add the pattern with a `scope` and a `note` that states its limits precisely. The catalog accepts false positives as long as they are declared.
3. Regenerate `rules/index.json` with `python3 validators/green-vibe index`.
4. Add a test on a conforming and a non-conforming fixture (`tests/unit/test_lang_catalogs.py`, fixtures in `tests/fixtures/lang/`).
5. Run the test suite, then update `CHANGELOG.md` and `CHANGELOG.fr.md`.

### File guards

Three optional guards reduce noise. Each is a list of regular expressions.

| Guard | Text read | Effect |
|---|---|---|
| `exclude_file` | Masked | The pattern stays silent if the code already handles the concern (`defer resp.Body.Close()`, `takeUntilDestroyed`…). A call quoted in a comment doesn't count |
| `exclude_import` | Raw | An import rules the pattern out (another framework, a virtualisation library) |
| `require_file` | Raw | The pattern applies only if the file contains one of the expressions (an `@angular/core` or `solid-js` import…) |

A guard acts on the whole file, so one that is too broad silences real candidates. Unlike patterns, guards are case-sensitive, and the engine evaluates them only once a pattern has matched.

### Pattern options

A pattern normally reads the masked text; with `"text": "raw"`, it reads literals too. With `"in_loop": true`, it keeps a finding only inside the body of a for or while loop, identified by indentation.

For indentation at the start of a line, write `^[ \t]*` and never `^\s*`: `\s` also swallows newlines, which makes the scan quadratic. A test checks this.

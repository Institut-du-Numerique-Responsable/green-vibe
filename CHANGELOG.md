# Changelog

**English** · [Français](CHANGELOG.fr.md)

This file records the changes in each version (SemVer).

## 1.0.0 (2026-12-28)

- Decision register and ignore list wired into the CLI: `audit` and `score`
  read `.green-vibe/decisions.md` (ACCEPTED hides a finding for that file,
  TODO stays visible) and `.green-vibe/ignore` (path patterns excluded from
  the scan, applied after directory expansion). Override with `--decisions` /
  `--ignore` or `GREEN_VIBE_DECISIONS` / `GREEN_VIBE_IGNORE`. The audit JSON
  reports `hidden_by_decisions` and the register path when anything was hidden.
- `score` command: weighted finding density per 1000 lines of code
  (high=3, medium=2, low=1), with `--json` for historisation. A score counts
  known patterns, not joules.
- Lean mode `GREEN_VIBE_LEAN` (comma-separated, case-insensitive): `report`
  replaces the full bilan with a one-line summary, `audit` silences the
  post-edit hook output, `all` or `1` disables everything. Detection and
  findings stay active either way.
- Sober installer: `rsync --delete --delete-excluded` replaces the full copy,
  so the installed tree carries only what the plugin loads and prunes files
  removed upstream. Development artifacts (`.git`, `tests/`, `evals/`,
  caches, `.remember`) are excluded, and the post-install validator check
  runs with `python3 -B` so no bytecode lands in the installed copy.
- `install.sh update`: pulls the source repository (fast-forward only) and
  re-syncs the installed copy, reporting the version change.
- Automatic updates: a fail-open `post_agent` hook (`green-vibe-auto-update`)
  checks the source repository at most once a day (stamp-throttled), pulls
  only on a clean tree and re-syncs the installed copy, then asks for
  `/reload-plugins`. Pause with `touch ~/.vibe/.green-vibe/no-autoupdate`.
  User scope only.
- `install.sh uninstall [project]` replaces the manual `rm -rf`; the project
  scope resolves to the caller's git root.

- 30 NR-TOK token sobriety rules (`rules/tokens.json`): replies, context,
  operations, model choice, quality and measurement. Each sheet carries the
  INR level (7 mandatory, 5 conditional, 18 recommended) and `see` links to
  the usage practices it overlaps. Never auto-selected; `rules tokens` shows
  them, with the level next to the priority.
- The bilan gains a "Sobriété des tokens" block (NR-TOK-030) after any task
  that ran tools or changed files. It invents no metric.
- `SKILL.md`: writing rules for replies (no em dash, no announced idea or
  list, no pseudo-cleft, epanorthosis, anaphora or binary antithesis). The
  bilan renderer drops its em dashes.
- Duplicates merged: NR-USAGE-005 (right model), 006 (deterministic tools),
  019 (agent panels) and 023 (dense answers) restated NR-TOK-023, 025, 024
  and 001. NR-TOK keeps their nuances (quality bar left to the user, cold
  start of each agent, `[utility_models]`, requested format) and the `see`
  links point to NR-TOK. 25 usage practices.
- NR-DATA-007 detects a PHP value concatenated after a SQL operator, and
  ignores a concatenated table name or prefix (`$wpdb->prefix`), the false
  positive fixed in green-claude #56. Regression tests cover that case and a
  multi-line `return`.
- Guide in English and French: seven new pages per language in `docs/` (home,
  reading an audit, recipes, frameworks, token sobriety, FAQ, writing a rule).
  `scripts/publish-wiki.py` copies `docs/` to the GitHub wiki.
- Docs fixed: special detectors return `REVIEW`, and the architecture page
  covers the update hook and its `git fetch`. Deleting `hooks.toml` also
  stops automatic updates.
- 312 rules. Tests: 89.

## 0.2.2 (2026-10-17)

- NR-USAGE-028 names the built-in agent `ask`, as the Vibe CLI does
  (`vibe --help`, `BuiltinAgentName`); the Vibe docs call it `default`.
  Reported upstream in mistralai/mistral-vibe#1279.

## 0.2.1 (2026-10-17)

Fixes from the 0.2.0 code review; no rule added or removed.

- Julia (`#= =#`) and Nim (`#[ ]#`) block comments are now masked, and a
  Julia transpose (`A'`) no longer opens a string.
- `select` detects Solid in plain `.js`/`.ts` files and Angular from
  `*.component.html` templates alone.
- 30 patterns bounded (`[^}]{0,2000}`, `[^>]{0,1000}`): audit time stays
  linear on files with an unclosed brace or bracket.
- File guards run only after a pattern's first hit; their case-sensitivity is
  documented.
- Tests: 61 (block comments, transpose, Solid/Angular detection, unclosed
  braces).

## 0.2.0 (2026-10-17)

Extended catalog and a broader Sustainable IT scope (Green IT, IT for Green,
IT for Social, Social for IT).

- 286 rules (+137): 128 cross-cutting, 129 languages and frameworks, 29 usage.
- 19 new catalogs: Go, Rust, PHP, Ruby, C#, Kotlin, Swift, C, C++, Scala,
  Julia, Nim, Zig, React, Vue, Angular, Svelte, Solid, and Astro.
- Existing languages extended (Python, JS/TS, Java, SQL, shell, HTML/CSS).
- Accessibility and inclusion: captions (NR-UX-009), zoom (NR-UX-010),
  visible focus (NR-UX-011), plain language (NR-UX-012), document language
  (NR-LANG-HTML-004), an essential task that works for everyone
  (NR-SERVICE-010), and the impact of choices shown to users (NR-UX-008).
- Cross-cutting: AI (deterministic baseline, measurement, quantisation,
  streaming, filtered data), network, NoSQL, distributed systems, mobile,
  IoT, and governance (a named owner, dated evidence, no self-certification).
- Vibe usage: 13 new practices, and the 16 existing ones checked against
  Vibe 2.26 and its documentation (`/compact`, `/branch`, `/rewind`, the
  `explore` subagent, bounded `vibe --prompt` runs, least privilege,
  AGENTS.md, skills, inclusive content). NR-USAGE-007/013 no longer promise
  an input queue.
- Engine: `exclude_file`, `exclude_import`, and `require_file` file guards,
  `in_loop` and `text` pattern options, masking for Rust (lifetimes),
  PHP/Ruby, and Julia/Nim, framework selection by detection (file name,
  import), and patterns compiled once.
- Review fixes: five `^\s*` patterns made linear (`^[ \t]*`); `exclude_file`
  reads the masked text and `exclude_import` handles imports; overly broad
  guards removed (NR-LANG-RS-005 `#[cfg(test)]`, NR-LANG-GO-001/002);
  single-pass PHP/Ruby masking (`'#'` inside a string); `async for`
  recognised.
- False positive fixed: NR-ALGO-009 no longer reads `function List(props)` as
  `list(x)` in JS.
- Provenance: each sheet carries `INR` and its referentials (RGESN, RGAA,
  WCAG); the correspondence matrix and `scripts/matrix.py` were removed.
- Documentation: in English, with a French translation (`docs/fr/`,
  `README.fr.md`, `evals/README.fr.md`, `CHANGELOG.fr.md`); troubleshooting,
  CLI options, data flow, and Sustainable IT wording (more than Green IT).

## 0.1.0 (2026-10-17)

First release: native Sustainable IT rules for Mistral Vibe.

- 149 NR-* rules as LLM-native sheets (`what/why/how/verify/limits`,
  provenance, RGESN reference): 13 cross-cutting families, 6 languages, and
  16 practices for using Vibe responsibly.
- Deterministic, context-driven selection engine (compact index + families).
- Static audit engine: 73 rules with detection (scoped regex, special
  detectors), string and comment masking, and FAIL/REVIEW statuses with
  limit notes.
- Normalised report with 5 statuses; `verified` only with evidence of a check
  that ran; teaching report (discret / pedagogique / audit modes).
- Fail-open Vibe `post_tool` hook that audits the content each write adds.
- Agent Plugins 1.0 plugin (skill, hooks, knowledge), installer, and 40 unit
  and integration tests.
- Documentation: installation, usage, architecture (shared core / adapter),
  rules, validators, and maintenance.

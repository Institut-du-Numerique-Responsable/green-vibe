# Contribute to Green Vibe

**English** · [Français](fr/maintenance.md)

There are several ways to improve Green Vibe: fix the audit engine, propose a rule, or work on the documentation and its translation. This page covers the tests to run, what we expect from a contribution, how versions are released and how this guide relates to the wiki.

## Tests

The test suite needs nothing but Python. Run it from the repository root:

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

| File | What it checks |
|---|---|
| `tests/unit/test_rules.py` | The full sheet schema, unique IDs, that every pattern compiles, the expected families |
| `tests/unit/test_select.py` | Scope detection, selection by family, the exclusion of usage rules |
| `tests/unit/test_audit.py` | Non-conforming fixtures trigger the expected rules and conforming ones trigger nothing; `FAIL` and `REVIEW` statuses; masking |
| `tests/unit/test_lang_catalogs.py` | One non-conforming fixture per language and framework triggers the expected rules, and the conforming Go and Rust fixtures trigger none; file guards and `in_loop`; selection by detected framework (React and Solid); linear time (no `^\s` in patterns, large masked blocks in every language) |
| `tests/unit/test_report.py` | Normalised statuses; `verified` needs evidence and a `FAIL` can't be overridden; the report claims no unmeasured environmental effect |
| `tests/unit/test_docs.py` | The translations, the links and the rule counts in this guide |
| `tests/integration/test_pipeline.py` | The whole chain from `select` to the report, the command line and the hook (clean input, silence, fail-open) |

If you change the catalog or the engine, the full suite must pass and `rules/index.json` must be regenerated with `python3 validators/green-vibe index`.

## Contribution

What we ask for comes down to one thing: anyone should be able to check where a rule comes from and how far its detection can be trusted.

1. A sheet has all the fields described in [rules.md](rules.md). Its content is in English, like the main documentation; the French translation follows in `docs/fr/`, `README.fr.md`, `evals/README.fr.md` and `CHANGELOG.fr.md`.
2. A rule that can be automated explains the limits of its detector in `note`. It comes with a conforming fixture, a non-conforming one and a test.
3. Provenance (`origin`) is mandatory. Without a verifiable reference, the contribution stays a draft until INR validates it.
4. A sheet makes an environmental claim only if a measurement backs it.
5. Code (validators, hook, tests) uses the standard library only and comes with its tests. A hook stays fail-open: an error on its side must never block the user.

## Release cycle

Green Vibe follows SemVer, in `VERSION` and in the `version` field of `plugin.json`. A fix bumps the patch, new rules bump the minor version, and a schema change bumps the major one. `CHANGELOG.md` and `CHANGELOG.fr.md` are updated for every release, and nothing is published without explicit approval from INR.

## Documentation and wiki

The pages you read in the GitHub wiki are a copy of the `docs/` folder. Make your edits in the repository, because the next copy overwrites anything changed in the wiki.

Each page exists in both languages and is listed in `PAGES`, in `scripts/publish-wiki.py`. The test in `tests/unit/test_docs.py` rejects a missing translation, a broken link or an outdated rule count. After a merge, a maintainer updates the wiki:

```bash
python3 scripts/publish-wiki.py          # list the pages
python3 scripts/publish-wiki.py --push   # replace the wiki content
```

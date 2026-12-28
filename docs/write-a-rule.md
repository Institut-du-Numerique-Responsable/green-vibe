# Write an eco-design rule for Green Vibe

**English** · [Français](fr/ecrire-une-regle.md)

To add a rule to Green Vibe, you write a JSON sheet, regenerate the index, then add a test proving that the defect gets caught. This page walks through those steps using a Python rule that already exists; the [rule base](rules.md#rule-sheet-schema) describes every field.

Before you write anything, find a verifiable reference, such as an RGESN or WCAG criterion. Without one, the rule will stay a draft.

## 1. Choose the file

A rule that holds in any language goes in `rules/core/<family>.json`. If it is specific to one language or framework, put it in `rules/lang/<language>.json`.

## 2. Write the sheet

Sheets are written in English. This is `NR-LANG-PY-009`, which asks for an HTTP session to be reused:

```json
{
 "id": "NR-LANG-PY-009",
 "title": "Reuse HTTP sessions, stream large bodies",
 "what": "Make repeated HTTP calls through one requests.Session/httpx.Client with timeouts; stream large uploads and downloads instead of reading them whole.",
 "why": "Module-level requests.get opens a new connection each time: DNS and TLS handshake repeated per call. An unbounded .content or read() loads the whole payload into memory.",
 "how": "with requests.Session() as s: s.get(url, timeout=(3, 10)); stream=True + iter_content(chunk_size=...) for large bodies.",
 "detect": {
  "automation": "partial",
  "patterns": [
   {
    "re": "\\brequests\\.(get|post|put|patch|delete)\\(",
    "scope": ["py"],
    "note": "Module-level requests call inside a loop: no connection reuse.",
    "exclude_file": ["requests\\.Session\\(", "httpx\\.(Async)?Client\\("],
    "in_loop": true
   }
  ]
 },
 "verify": {
  "method": "review",
  "how": "Repeated calls go through a shared session; large bodies are streamed."
 },
 "limits": [],
 "priority": "medium",
 "applies": ["py", "backend"],
 "origin": ["INR", "RGESN 7.2"],
 "rgesn": "7.2",
 "see": ["NR-BACK-001", "NR-BACK-009"]
}
```

The `detect` part deserves some attention, because it determines how good the findings are. With `automation: partial`, they come out as `REVIEW`. The value `full` would turn them into `FAIL`, so keep it for a pattern that leaves no ambiguity.

A single call to `requests.get` does no harm. The `in_loop` option therefore keeps only calls made inside a loop, and `exclude_file` silences the rule if the file already uses a session. That leaves `note`, which readers see next to the finding: use it to say what the pattern has no way of knowing.

## 3. Regenerate the index

```bash
python3 validators/green-vibe index
```

## 4. Try and test

Try the rule by hand first, on a faulty file and on a correct one:

```bash
python3 validators/green-vibe audit example.py
```

Then add a faulty file to `tests/fixtures/lang/` and the expected rule to `EXPECTED`, at the top of `tests/unit/test_lang_catalogs.py`. Write a correct case too, which must trigger nothing. Now run the whole suite:

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

A test will probably fail on the number of rules, which this guide mentions, so update it. Search for the old total in the READMEs, `plugin.json` and the other pages as well, since no test covers those.

## 5. Finish the contribution

Add a line to `CHANGELOG.md` and to `CHANGELOG.fr.md`, then go over the requirements in [Maintenance and contributing](maintenance.md#contribution) before you open your pull request.

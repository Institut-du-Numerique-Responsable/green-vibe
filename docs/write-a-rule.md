# Write an eco-design rule for Green Vibe

**English** · [Français](fr/ecrire-une-regle.md)

This page follows an existing Python rule, from JSON to test. [Rule base](rules.md#rule-sheet-schema) describes all the fields.

## 1. Choose the file

| Your rule applies to | File |
|---|---|
| All languages | `rules/core/<family>.json` |
| One language or framework | `rules/lang/<language>.json` |

Find a verifiable reference first. Without it, the rule stays a draft.

## 2. Write the sheet

Write it in English. Here is `NR-LANG-PY-009`:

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

| Choice | Effect |
|---|---|
| `automation: partial` | The finding comes out as `REVIEW`. `full` gives `FAIL`: keep it for an unambiguous pattern |
| `exclude_file` | The rule stays silent if the file already uses a session |
| `in_loop` | The rule keeps the calls placed in a loop |
| `note` | The reader sees it next to the finding. Say what the pattern cannot know |

## 3. Regenerate the index

```bash
python3 validators/green-vibe index
```

## 4. Try and test

```bash
python3 validators/green-vibe audit example.py
```

Try a faulty file and a correct one. Then add a faulty file to `tests/fixtures/lang/` and the expected rule to `EXPECTED`, at the top of `tests/unit/test_lang_catalogs.py`. Write a correct case too, which must trigger nothing.

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

This guide states the number of rules. A test fails until you update it. Search for the old total in the READMEs, `plugin.json` and the other pages too, which no test covers.

## 5. Finish the contribution

Add a line to `CHANGELOG.md` and to `CHANGELOG.fr.md`, then follow [Maintenance and contributing](maintenance.md#contribution).

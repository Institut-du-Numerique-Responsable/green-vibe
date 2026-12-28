# Green Vibe audit commands to copy

**English** · [Français](fr/recettes.md)

These are the Green Vibe commands for auditing code, looking up rules, producing a report or tracking a project over time. Run them from the root of your project, after a user-scope [installation](installation.md). You can also ask Vibe for the same thing in your own words.

Most of them use this variable, which you set once per terminal:

```bash
GV="$HOME/.vibe/plugins/green-vibe"
```

## Audit a folder

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Findings appear in the terminal, one per line, while the detail goes to the file as JSON.

## Audit the files you changed

Before a commit, it is quicker to look only at what you have just changed:

```bash
git diff --name-only -z --diff-filter=ACMR | xargs -0 python3 "$GV/validators/green-vibe" audit > /tmp/gv-audit.json
```

## Read rules

You can ask for a single rule, the rules of one language or a whole family:

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004    # one rule
python3 "$GV/validators/green-vibe" rules lang-python    # one language
python3 "$GV/validators/green-vibe" rules data           # one family
```

## Know which rules concern a folder

```bash
python3 "$GV/validators/green-vibe" select src/ --family ai
```

`--family` adds a family that the files themselves do not reveal, AI in this case. The `stats` command lists the possible names.

## Produce a report

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json --intervention "Pagination of /orders" --mode discret
```

The `discret` mode keeps it brief; `pedagogique` and `audit` say more. Add `--json` to keep the full report.

## Declare a verification

A rule is marked as verified only if you supply evidence, such as the test that covers it:

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json \
  --selected NR-DATA-004 \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Pagination of /orders"
```

The script takes your word for it, so only declare a check that you have run and that passes.

## Stop a script on a `FAIL`

The audit informs without blocking: it exits with code `0` whether or not it finds anything. To stop a CI job or a script, read its JSON:

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
python3 -c 'import json,sys; sys.exit(any(f["status"] == "FAIL" for f in json.load(open("/tmp/gv-audit.json"))["findings"]))'
```

The second command exits with code `1` if a `FAIL` remains.

## Record a decision

When you decide to keep code that was flagged, or to fix it later, write it down in `.green-vibe/decisions.md` at the root of the project:

```text
NR-LANG-SQL-001  scripts/export.sql  ACCEPTED  full export on purpose
NR-BACK-001      src/client.py       TODO      add a timeout
```

`ACCEPTED` hides the finding for that rule and file, both in the agent's replies and in the `audit` command, which prints how many findings it hid. `TODO` keeps it visible until you fix it.

The path must be written exactly as the audit prints it, which means always running the audit from the project root. To exclude whole paths, such as test files, write one regular expression per line in `.green-vibe/ignore`.

## Track a project over time

```bash
python3 "$GV/validators/green-vibe" score src/
```

The score weighs each finding by priority and divides the total by 1,000 lines of code. Compare it with last month's, on the same folder. If it goes down, your code contains fewer known patterns; to prove a real gain, measure requests, bytes and CPU time.

## Shorten the output

```bash
export GREEN_VIBE_LEAN=report,audit
```

`report` cuts the report to one line and `audit` silences the hook; `all` does both. Detection does not change.

## Pause automatic updates

```bash
touch ~/.vibe/.green-vibe/no-autoupdate
```

Delete this file to turn them back on.

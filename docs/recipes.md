# Green Vibe audit commands to copy

**English** · [Français](fr/recettes.md)

Run these commands from the root of your project, after a user-scope [installation](installation.md). You can also ask Vibe for the same thing in your own words.

```bash
GV="$HOME/.vibe/plugins/green-vibe"
```

## Audit a folder

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

The terminal shows one line per finding, the file receives the detail as JSON.

## Audit the files you changed

```bash
git diff --name-only -z --diff-filter=ACMR | xargs -0 python3 "$GV/validators/green-vibe" audit > /tmp/gv-audit.json
```

## Read rules

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004    # one rule
python3 "$GV/validators/green-vibe" rules lang-python    # one language
python3 "$GV/validators/green-vibe" rules data           # one family
```

## Know which rules concern a folder

```bash
python3 "$GV/validators/green-vibe" select src/ --family ai
```

`--family` adds a family that the files do not reveal. `stats` lists the family names.

## Produce a report

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json --intervention "Pagination of /orders" --mode discret
```

Replace `discret` (brief) with `pedagogique` or `audit` for more detail. Add `--json` to keep the full report.

## Declare a verification

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json \
  --selected NR-DATA-004 \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Pagination of /orders"
```

Declare a check that you ran and that passes.

## Stop a script on a `FAIL`

The audit exits with code `0`, with or without findings. To block, read its JSON:

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
python3 -c 'import json,sys; sys.exit(any(f["status"] == "FAIL" for f in json.load(open("/tmp/gv-audit.json"))["findings"]))'
```

The second command exits with code `1` if a `FAIL` remains.

## Record a decision

Create `.green-vibe/decisions.md` at the root of your project:

```text
NR-LANG-SQL-001  scripts/export.sql  ACCEPTED  full export on purpose
NR-BACK-001      src/client.py       TODO      add a timeout
```

`ACCEPTED` hides the finding for that rule and that file, in the agent's replies and in the `audit` command, which prints how many findings it hid. `TODO` keeps it visible. Write the path as the audit prints it, and run the audit from the root of your project.

To exclude whole paths, such as test fixtures, write one regular expression per line in `.green-vibe/ignore`.

## Track a project over time

```bash
python3 "$GV/validators/green-vibe" score src/
```

The score weighs each finding by priority and divides the total by 1,000 lines of code. Compare it with last month's score on the same folder. A lower score means fewer known patterns: measure requests, bytes and CPU time to prove a gain.

## Shorten the output

```bash
export GREEN_VIBE_LEAN=report,audit
```

`report` cuts the report to one line and `audit` silences the hook. The detection does not change. `all` turns on both.

## Pause automatic updates

```bash
touch ~/.vibe/.green-vibe/no-autoupdate
```

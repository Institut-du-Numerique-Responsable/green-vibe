# Install and configure Green Vibe in Mistral Vibe

**English** · [Français](fr/installation.md)

Green Vibe installs as a Mistral Vibe plugin: clone the repository and run `./scripts/install.sh`, either for all your projects or for a single one. It then works without any configuration. This page also explains how to adjust it, keep it up to date and remove it.

## Prerequisites

You need Mistral Vibe, `python3 >= 3.10` and `rsync`. The plugin uses the Agent Plugins 1.0 format, which Vibe loads as is. Its Python code relies only on the standard library, so there are no dependencies to install. `rsync` keeps the installed copy in sync and removes stale files.

The installer checks the Python version and looks for `rsync` before it starts. It copies only what the plugin needs and leaves out development files (`.git`, `tests/`, `evals/`, caches).

## Installation

### User scope (recommended)

With no argument, the installer puts the plugin in your home folder. It is then available in all your projects and updates itself.

```bash
./scripts/install.sh            # copies to ~/.vibe/plugins/green-vibe
```

### Project scope (trusted folder required)

This option limits the plugin to one project. Vibe will only load it if you have marked the folder as trusted.

```bash
./scripts/install.sh project    # copies to ./.vibe/plugins/green-vibe
```

### Check in Vibe

Type `/reload-plugins` or restart Vibe, then type `/plugins`: `green-vibe` should appear with its components (skill, hooks and knowledge).

From there you can call the skill yourself with `/green-vibe`, or let the model load it when a task involves eco-design, accessibility, sobriety or code review. The `description` in SKILL.md spells out the cases it covers.

### Skill-only installation (no plugin)

You can use the skill without the plugin, but you lose the hooks and the knowledge, which only the plugin brings. That is why the plugin remains the recommended route.

Copy `skills/green-vibe/` to `~/.vibe/skills/` or `.vibe/skills/`, and the rest of the repository (`rules/`, `references/`, `validators/`) next to it. SKILL.md finds the validators through the `GV` variable, which points to the Green Vibe root and which you need to set in the session:

```bash
export GV="$HOME/.vibe/skills/green-vibe-root"   # example: wherever you copied the repository
python3 "$GV/validators/green-vibe" stats
```

## Configuration

None of this is required. These options are there to cut noise or change the default behaviour.

| Option | Effect |
|---|---|
| Turn off the audit hook | Remove `ai.mistral.vibe/hooks.toml` from the installed copy. This also turns off automatic updates, and `install.sh update` restores the file. The hook is fail-open: even when active, it never blocks |
| Accept a finding | Add `.green-vibe/decisions.md` at the root of the audited project (`NR-XXX  file  ACCEPTED/TODO  reason`). `ACCEPTED` hides the finding for that rule and file, both in the model's replies and in the command-line audit, which reports how many findings it hid. `TODO` keeps it visible |
| Exclude paths | List the path patterns to skip in `.green-vibe/ignore` |
| Force rule families | `select --family ai --family infra`, for a task that context detection cannot guess |
| Pause automatic updates | `touch ~/.vibe/.green-vibe/no-autoupdate`. The update hook exits at once, the audit hook keeps running |
| Lean mode | Set `GREEN_VIBE_LEAN=report,audit` (or `all`): `report` cuts the report to one line, `audit` silences the hook. Detection stays active |

## Check the installation

To confirm that the files are in place, run `stats` from the installed copy:

```bash
python3 ~/.vibe/plugins/green-vibe/validators/green-vibe stats
# should print 312 rules and the families
```

In Vibe, `/plugins` should list `green-vibe` and `/green-vibe` should load the skill.

## Update

The `update` mode pulls the source repository, fast-forward only, then syncs the installed copy:

```bash
git -C <green-vibe repository> pull   # optional: update mode pulls by itself
./scripts/install.sh update            # syncs the user-scope copy
# then, in Vibe: /reload-plugins
```

It always tells you what it did. It prints the version change (`0.2.2 -> 0.2.3`) or, if your source repository has uncommitted changes, syncs them as they are with a warning.

A session that is already open keeps the version of the plugin it started with. Type `/reload-plugins` to switch to the new one.

## Automatic updates

In user scope, the plugin updates itself. The installer records where the source repository lives in `~/.vibe/.green-vibe/`, and a hook checks it for changes at the end of a turn, at most once a day. A stamp file keeps track of the last check, so every other turn costs a single `stat`.

If there is something new, the hook pulls it, syncs the installed copy and asks you to type `/reload-plugins`. Until you do, the session keeps its version. The hook only fast-forwards, and only when the source repository is clean, so it never touches uncommitted work. If anything goes wrong, it stops without blocking you.

| Control | Command |
|---|---|
| Pause auto-update | `touch ~/.vibe/.green-vibe/no-autoupdate` |
| Resume | `rm ~/.vibe/.green-vibe/no-autoupdate` |
| Update now | `./scripts/install.sh update` |

A project-scope copy never updates on its own: the project decides when it changes.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `install.sh` refuses to continue | `python3` is missing or older than 3.10, or `rsync` is not in your PATH | Install Python 3.10+ and rsync, then check `python3 --version` and `rsync --version` |
| `green-vibe` is missing from `/plugins` | The session was open before the installation | Type `/reload-plugins` or restart Vibe |
| The project-scope installation is ignored | Vibe does not consider the folder trusted | Trust the folder, then type `/reload-plugins` |
| The hook says nothing after a write | That is normal when there is nothing to report. Otherwise it hit an error and swallowed it (fail-open) | Run the audit by hand: `python3 <root>/validators/green-vibe audit <file>` |
| `select` keeps no rule | No language is recognised in the given paths | Force a family: `select <paths> --family <family>` |

## Uninstall

```bash
./scripts/install.sh uninstall             # user scope
./scripts/install.sh uninstall project    # project scope
# then /reload-plugins
```

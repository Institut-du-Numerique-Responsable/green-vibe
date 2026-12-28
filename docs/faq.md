# Green Vibe FAQ

**English** · [Français](fr/questions-frequentes.md)

For an installation problem, see [troubleshooting](installation.md#troubleshooting) first.

## Why does Vibe not apply the rules?

The model chooses whether to load the skill. Type `/green-vibe`. If you installed the plugin, the hook also audits each write the agent makes, without waiting for that choice.

## Why does the audit find nothing, even on a bad file?

Check the path. The audit returns `"count": 0` for a missing file, with no error message. It also ignores file types outside the catalog.

## What if the audit reports correct code?

A `REVIEW` is a candidate, not a verdict. [Record your decision](recipes.md#record-a-decision) so that the agent and the audit stop showing it, then [open an issue](https://github.com/Institut-du-Numerique-Responsable/green-vibe/issues) with a minimal example.

## Why does the hook come back after I delete `hooks.toml`?

An update syncs the installed copy again and restores this file. The file also declares the automatic update hook: deleting it turns off both. Delete it again after each `install.sh update`.

## Why did my changes in the installed copy disappear?

The installer aligns `~/.vibe/plugins/green-vibe` with the source repository and removes the rest. Make your changes in the source repository.

## Does Green Vibe send my code anywhere?

No. The audit runs on your machine, with the Python standard library. The update hook contacts the source Git repository at most once a day, without sending your code. Vibe sends your exchanges to the model, as in any session.

## Is my project RGESN compliant if the audit finds nothing?

You cannot conclude that. The audit searches for patterns in code, and many criteria cover organisation, hosting or design.

## Can I use Green Vibe for clients?

Yes. The Apache-2.0 (code) and CC BY 4.0 (rules and documentation) licences allow commercial use. If you redistribute the project, keep the notices and the attribution. See the [licence](../LICENSE).

## Is there a version for other agents?

Yes: [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) for Claude Code and [Green Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex) for OpenAI Codex.

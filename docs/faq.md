# Green Vibe FAQ

**English** · [Français](fr/questions-frequentes.md)

Answers to the questions people ask most about Green Vibe: rules that seem to be ignored, audits that find nothing or too much, the privacy of your code, RGESN compliance and commercial use. For a problem installing it in Mistral Vibe, see [troubleshooting](installation.md#troubleshooting) instead.

## Why does Vibe not apply the rules?

The model decides whether to load the skill, and it can miss the cue. Type `/green-vibe` to ask for it explicitly. If you installed the plugin, the hook audits what the agent writes in any case, whatever the model decided.

## Why does the audit find nothing, even on a bad file?

Most often the path is wrong: for a missing file, the audit returns `"count": 0` with no error message. It also skips file types that the catalog does not cover. And since it only looks for known patterns, a defect can slip past it.

## What if the audit reports correct code?

[Record your decision](recipes.md#record-a-decision) and the finding will disappear from both the agent's replies and the audit. This is expected: a `REVIEW` asks for your opinion, it does not condemn the code. If the rule really is wrong, [open an issue](https://github.com/Institut-du-Numerique-Responsable/green-vibe/issues) with a minimal example so that we can fix it.

## Why does the hook come back after I delete `hooks.toml`?

Because an update syncs the installed copy and restores that file. You need to delete it again after each `install.sh update`. Bear in mind that `hooks.toml` also declares the automatic update, so deleting it turns off both.

## Why did my changes in the installed copy disappear?

The installer aligns `~/.vibe/plugins/green-vibe` with the source repository and removes anything that doesn't come from it. Make your changes in the source repository and they will be copied at the next sync.

## Does Green Vibe send my code anywhere?

No, the audit runs entirely on your machine, with the Python standard library. The update hook does contact the source Git repository, at most once a day, but it does not send your code there. Vibe itself sends your exchanges to the model, as in any session.

## Is my project RGESN compliant if the audit finds nothing?

The audit can't tell you that. It looks for patterns in code, while many criteria are about how the service is organised, hosted or designed.

## Can I use Green Vibe for clients?

Yes, commercial use is allowed. The code is under the Apache-2.0 licence, the rules and documentation under CC BY 4.0. If you redistribute the project, keep the notices and the attribution. The [licence](../LICENSE) has the details.

## Is there a version for other agents?

Yes: [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) for Claude Code and [Green Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex) for OpenAI Codex.

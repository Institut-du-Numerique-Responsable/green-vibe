# Green Vibe architecture

**English** · [Français](fr/architecture.md)

Green Vibe has two parts: a rule core that knows nothing about Mistral Vibe, and an adapter that connects the two. Keeping them apart will let other agents reuse the rules. This page shows the folders, how data moves between the commands and the reason behind each technical choice.

## Overview

```text
green-vibe/
├── plugin.json                    Agent Plugins 1.0 manifest (namespace greenVibe)
├── skills/green-vibe/SKILL.md     Model entry point: pipeline, disciplines, report
├── rules/                         SHARED CORE (no Vibe dependency)
│   ├── index.json                 Compact index (one line per rule, generated)
│   ├── core/*.json                13 cross-cutting families (128 rules)
│   ├── lang/*.json                19 languages + 6 frameworks (129 rules)
│   ├── usage.json                 25 practices for using Vibe
│   └── tokens.json                30 NR-TOK token sobriety rules
├── references/                    3U, measurement, criteria, AI charter
├── validators/
│   ├── green-vibe                 CLI launcher (no installation)
│   └── green_vibe/
│       ├── cli.py                 Command dispatch: select, rules, audit, score, report, index, stats
│       ├── rules.py               Rule catalog loading and index generation
│       ├── context.py             File enumeration, scope detection, family selection
│       ├── audit.py               Static audit engine (masking, pattern matching, special detectors)
│       ├── decisions.py           Decision register (.green-vibe/decisions.md) and ignore list parser
│       └── report.py              Normalised statuses, lean mode, pedagogical bilan renderer
├── ai.mistral.vibe/
│   ├── hooks.toml                 post_tool hook (audits what was written, fail-open)
│   ├── hooks/post_edit.py         Hook implementation (honours GREEN_VIBE_LEAN=audit)
│   └── knowledge/nr-referentiels/ Knowledge entry (referential routing)
├── scripts/                       install.sh, auto_update.sh (post_agent hook), publish-wiki.py
├── tests/                         unit + integration + fixtures (fixtures/lang/ per language)
├── evals/                         Demo scenarios
└── docs/                          English documentation (French in docs/fr/)
```

## Shared core and adapter

The **core** is `rules/` and `references/`. Its sheets do not mention the agent, except in `rules/usage.json` and `rules/tokens.json`, which are specific to each assistant. You can extract it as it stands to build a Sustainable IT reference shared by several coding agents.

The **adapter** is `skills/`, `ai.mistral.vibe/` and `validators/`. It holds whatever is tied to Vibe: the sequence of steps, the hooks and the shape of the report.

## Data flow

```text
project files ──> select ──> selected rule IDs ─┐
      │                                         ├──> report ──> teaching report
      └────────> audit ──> FAIL/REVIEW findings ┘      (text or --json)
                    │    ▲                              GREEN_VIBE_LEAN=report -> one-line summary
                    │    └─ .green-vibe/decisions.md (ACCEPTED hides, TODO stays)
                    │    └─ .green-vibe/ignore (path patterns excluded)
                    └─ score (weighted density per 1000 lines, --json for history)
                                ▲
Vibe write (write_file|edit) ──> post_edit.py hook ──> additional_context
                                GREEN_VIBE_LEAN=audit -> silence
```

`select` and `audit` write their JSON to **stdout**. `audit` adds a readable summary on **stderr**, which leaves the JSON intact when you redirect it to a file.

`audit` and `score` look for `.green-vibe/decisions.md` and `.green-vibe/ignore` in the working directory, unless you give another path with `--decisions` and `--ignore` or the `GREEN_VIBE_DECISIONS` and `GREEN_VIBE_IGNORE` variables. If the register hid any findings, the JSON contains `hidden_by_decisions` and `decisions_file`.

`report` works from that JSON and grants `verified` only to rules passed with `--verified RULE=evidence`. `GREEN_VIBE_LEAN=report` cuts its output to one line.

The hook reuses the same engine, but only on the content the write has just added. `GREEN_VIBE_LEAN=audit` (or `all`/`1`) silences it.

## Design choices

| Choice | Reason |
|---|---|
| Agent Plugins 1.0 plugin | It is Vibe's native format (skills, hooks, knowledge) and matches the INR proposal |
| JSON index and deterministic selection | Selection has to be fast, explainable and reproducible, which RAG does not guarantee |
| Python validators, standard library | No dependencies, runs anywhere, easy to test |
| Five statuses, with `verified` reserved | Declaring is not verifying: the evidence is the check that ran |
| Decision register and ignore list in the CLI | A dismissed finding should not come back on every run; the audit reports how many it hid |
| Weighted score | A density per 1000 lines can be tracked over time; it counts patterns, not joules |
| Lean mode (`GREEN_VIBE_LEAN`) | Verbose output costs tokens, so it makes sense to cut it once the rules are known |
| Fail-open `post_tool` hook | Every write is audited without ever blocking the work |
| Report described in SKILL.md and rendered by `report` | The explanation is mandatory, but it rests on real results |
| Masking of strings and comments | Fewer false positives: code quoted in a literal does not run |

## Vibe capabilities used

The plugin relies only on what Vibe offers natively.

| Capability | Class | Use |
|---|---|---|
| Native skills + Agent Plugins 1.0 plugins | native (verified) | distribution, pipeline entry point |
| `post_tool` hooks (`additional_context`) | native (verified) | automatic audit of what was written |
| `KNOWLEDGE.md` knowledge | native (presence verified; injection behaviour checked at install) | referential routing |
| Bash and file tools | native | running the validators |
| `post_agent` hook | native (documented) | automatic update, at most one check a day; the report stays in SKILL.md, because forcing a retry costs a full turn |
| `UserPromptSubmit` hook | unavailable | no context cache before the prompt is sent |
| Vector RAG | unavailable (and not wanted) | deterministic selection by index |

## Product integration (for Mistral teams)

This section is for the Vibe product team and serves as an integration file for any joint work. The architecture was designed so that native adoption takes as little effort as possible.

1. **No code to change.** The plugin works with Vibe as it is; installing it means copying a directory.
2. **Content you can extract.** `rules/` and `references/` form a standalone core in documented JSON. It can support a native integration (a skill offered at onboarding, the basis of an audit mode) or a reference shared between assistants.
3. **Clear rights.** The code is under Apache-2.0, the content under CC BY 4.0, and INR is the author.
4. **No external service.** There is no telemetry and no pip or npm dependency, and the audit makes no network call. The update hook runs `git fetch` on the source repository at most once a day. Both hooks have an explicit timeout and are fail-open.
5. **Possible channels** (see the INR proposal, levels 1 to 3): a page in the Vibe documentation that lists the plugin, the plugin registry, and later a Sustainable IT skill offered by default, with usage practices written together.

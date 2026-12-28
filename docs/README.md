# Green Vibe guide

**English** · [Français](fr/README.md)

Green Vibe helps [Mistral Vibe](https://docs.mistral.ai/vibe/code/overview) write sober, accessible, reliable and ethical code. It gives the agent Sustainable IT rules, audits the code on your machine and explains its choices in a report.

## Try it in three steps

1. Clone the repository and run the installer. You need Mistral Vibe, `python3` 3.10 or later and `rsync`.

   ```bash
   git clone https://github.com/Institut-du-Numerique-Responsable/green-vibe.git
   cd green-vibe
   ./scripts/install.sh
   ```

2. In Vibe, type `/reload-plugins`, then `/plugins` to check that `green-vibe` appears.
3. Type `/green-vibe` and describe your task.

## Use Green Vibe

| You want to | Page |
|---|---|
| Install, configure, update or remove the plugin | [Installation](installation.md) |
| Follow an intervention, from rule selection to report | [Usage](usage.md) |
| Understand a finding and choose what to fix | [Read an audit](read-an-audit.md) |
| Copy a command for your case | [Recipes](recipes.md) |
| Know the frameworks cited: RGESN, GR491, RGAA, Opquast | [Frameworks](frameworks.md) |
| Cut the tokens Vibe uses | [Token sobriety](token-sobriety.md) |
| Solve a problem | [FAQ](faq.md) |

## Contribute

| You want to | Page |
|---|---|
| Run the tests and prepare a contribution | [Maintenance and contributing](maintenance.md) |
| Add a rule, from JSON to test | [Write a rule](write-a-rule.md) |
| Know the catalog, its fields and its governance | [Rule base](rules.md) |
| Know the commands and the audit engine | [Validators](validators.md) |
| Understand the repository layout | [Architecture](architecture.md) |

## The rules

| Set | Rules | Example |
|---|---|---|
| Cross-cutting families | 128 | Paginate a large collection with a cursor |
| Languages and frameworks | 129 | Reuse an HTTP session in Python |
| Use of Vibe | 25 | Give a complete brief up front |
| Token sobriety | 30 | Search before reading |

## What Green Vibe does not do

- It certifies no compliance with RGESN, RGAA or GR491.
- It measures neither energy, nor water, nor carbon.
- It does not block your work: the audit hook informs the agent and lets the write through.

The [README](../README.md) presents the approach and the [changelog](../CHANGELOG.md) lists the changes.

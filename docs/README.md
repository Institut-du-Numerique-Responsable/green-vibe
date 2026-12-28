# Green Vibe guide

**English** · [Français](fr/README.md)

Green Vibe is a plugin for [Mistral Vibe](https://docs.mistral.ai/vibe/code/overview), Mistral's coding agent. It gives the agent Sustainable IT rules for writing sober, accessible, reliable and ethical code, checks that code on your machine, and closes with a report on what was applied and why.

The point is to raise these questions while the code is being written. Missing pagination or a form that can't be used from the keyboard is cheap to fix within the hour, and much less so once it has shipped.

## Try it in three steps

1. Clone the repository and run the installer. You need Mistral Vibe, `python3` 3.10 or later and `rsync`.

   ```bash
   git clone https://github.com/Institut-du-Numerique-Responsable/green-vibe.git
   cd green-vibe
   ./scripts/install.sh
   ```

2. In Vibe, type `/reload-plugins`, then `/plugins` to check that `green-vibe` appears.
3. Type `/green-vibe` and describe your task.

## Day to day

[Installation](installation.md) covers the two ways to install the plugin, its settings and its updates. To see what happens between your request and the final report, read [Usage](usage.md).

When the audit flags something, [Read an audit](read-an-audit.md) helps you decide whether it is a real problem. The most useful commands are collected in the [recipes](recipes.md), and common snags in the [FAQ](faq.md).

Two pages go into narrower topics: the [frameworks](frameworks.md) the rules draw on (RGESN, GR491, RGAA, Opquast), and [token sobriety](token-sobriety.md), which is about limiting what Vibe itself uses.

## What the rules cover

The catalog has 128 general rules that apply whatever the language, such as paginating a large collection with a cursor. Another 129 are specific to a language or framework: in Python, for example, reusing an HTTP session.

The rest are about how you work with the agent. There are 25 practices for using Vibe, such as giving a complete brief up front, and 30 token sobriety rules, such as searching before reading.

## What Green Vibe does not do

Green Vibe does not certify compliance with RGESN, RGAA or GR491, and it does not measure energy, water or carbon. Nor does it get in the way of your work: when the audit hook spots a defect, it tells the agent and lets the write go through.

## Contribute

To fix or extend the project, start with [Maintenance and contributing](maintenance.md), which explains the tests and what we expect. [Write a rule](write-a-rule.md) follows a complete example from JSON to test. The other three pages are reference material: the [rule base](rules.md), the [validators](validators.md) and the repository [architecture](architecture.md).

The [README](../README.md) presents the overall approach, and the [changelog](../CHANGELOG.md) lists the changes.

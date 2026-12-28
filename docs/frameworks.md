# RGESN, GR491, RGAA: the frameworks behind Green Vibe

**English** · [Français](fr/referentiels.md)

Green Vibe draws its rules from four sources: RGESN 2024 for eco-design, GR491 for responsible design, RGAA and WCAG for accessibility, and Opquast for web quality. The `NR-*` identifiers belong to the project, but each sheet records where the rule comes from, so you can always go back to the original text.

| Framework | Topic | Where to find it |
|---|---|---|
| [RGESN 2024](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Eco-design of digital services (France), 78 criteria | `rgesn` field and `RGESN` line of `rules` |
| [GR491](https://gr491.isit-europe.org/) | Responsible design, by INR | Cross-cutting reference of the catalog |
| RGAA 4.1 and WCAG 2.2 | Accessibility | `NR-UX-001`, `NR-UX-009` to `NR-UX-012`, `NR-LANG-HTML-003` |
| Opquast | Web quality | `NR-UX-006`, `NR-API-006`, `NR-LANG-HTML-003` |

## Find the criterion behind a rule

A sheet lists its sources in `origin` and, when there is one, the matching RGESN criterion in `rgesn`. Both appear when you print the rule:

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules NR-DATA-004
```

Here, the last line reads: `AUTO : partial | RGESN: 7.1 | ORIGIN: INR, RGESN 7.1`.

## Does applying a rule make you compliant?

No. Applying a rule linked to a criterion moves you forward on that criterion without proving that your service meets it. An RGESN criterion often covers the whole service, whereas a rule looks at one piece of code. For a formal assessment, work from the text of the framework, note the version you used and keep your evidence.

## The guides the agent consults

Some questions can't be settled by a coding rule: is this feature worth building at all? Are we entitled to claim this gain? Depending on the task, the agent then opens one of these guides.

| Topic | File |
|---|---|
| Value of a service or an AI feature | [3U method](../references/three-u.md) |
| Measurement and environmental claims | [Measurement](../references/measurement.md) |
| Choice of the right framework | [Criteria](../references/criteria.md) |
| Commitments on AI | [Responsible AI charter](../references/responsible-ai-charter.md) |

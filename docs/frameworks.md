# RGESN, GR491, RGAA: the frameworks behind Green Vibe

**English** · [Français](fr/referentiels.md)

The `NR-*` identifiers belong to Green Vibe. Each sheet cites its provenance in `origin` and, when one exists, the related RGESN criterion in `rgesn`.

| Framework | Topic | Where to find it |
|---|---|---|
| [RGESN 2024](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Eco-design of digital services (France), 78 criteria | `rgesn` field and `RGESN` line of `rules` |
| [GR491](https://gr491.isit-europe.org/) | Responsible design, by INR | Cross-cutting reference of the catalog |
| RGAA 4.1 and WCAG 2.2 | Accessibility | `NR-UX-001`, `NR-UX-009` to `NR-UX-012`, `NR-LANG-HTML-003` |
| Opquast | Web quality | `NR-UX-006`, `NR-API-006`, `NR-LANG-HTML-003` |

## Find the criterion of a rule

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules NR-DATA-004
```

The last line gives the criterion: `AUTO : partial | RGESN: 7.1 | ORIGIN: INR, RGESN 7.1`.

## What this link proves

A rule linked to a criterion helps you work on it. It does not prove that your service meets it. For a formal assessment, start from the text of the framework, note its version and keep your evidence.

## The guides the agent reads for the task

| Topic | File |
|---|---|
| Value of a service or an AI feature | [3U method](../references/three-u.md) |
| Measurement and environmental claims | [Measurement](../references/measurement.md) |
| Choice of the right framework | [Criteria](../references/criteria.md) |
| Commitments on AI | [Responsible AI charter](../references/responsible-ai-charter.md) |

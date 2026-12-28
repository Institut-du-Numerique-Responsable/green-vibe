# RGESN, GR491, RGAA : les référentiels de Green Vibe

[English](../frameworks.md) · **Français**

Les identifiants `NR-*` appartiennent à Green Vibe. Chaque fiche cite sa provenance dans `origin` et, s'il existe, le critère RGESN lié dans `rgesn`.

| Référentiel | Sujet | Où le retrouver |
|---|---|---|
| [RGESN 2024](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Écoconception des services numériques, 78 critères | Champ `rgesn` et ligne `RGESN` de `rules` |
| [GR491](https://gr491.isit-europe.org/) | Conception responsable, de l'INR | Référence transversale du catalogue |
| RGAA 4.1 et WCAG 2.2 | Accessibilité | `NR-UX-001`, `NR-UX-009` à `NR-UX-012`, `NR-LANG-HTML-003` |
| Opquast | Qualité web | `NR-UX-006`, `NR-API-006`, `NR-LANG-HTML-003` |

## Retrouver le critère d'une règle

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules NR-DATA-004
```

La dernière ligne donne le critère : `AUTO : partial | RGESN: 7.1 | ORIGIN: INR, RGESN 7.1`.

## Ce que ce lien prouve

Une règle liée à un critère vous aide à le travailler. Elle ne prouve pas que votre service le respecte. Pour une évaluation officielle, partez du texte du référentiel, notez sa version et gardez vos preuves.

## Les guides que l'agent lit selon la tâche

| Sujet | Fichier |
|---|---|
| Utilité d'un service ou d'une fonction d'IA | [Méthode des 3U](../../references/three-u.md) |
| Mesure et affirmations environnementales | [Mesure](../../references/measurement.md) |
| Choix du bon référentiel | [Critères](../../references/criteria.md) |
| Engagements sur l'IA | [Charte IA responsable](../../references/responsible-ai-charter.md) |

Ces fichiers sont en anglais.

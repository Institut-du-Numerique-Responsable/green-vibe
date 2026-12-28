# RGESN, GR491, RGAA : les référentiels de Green Vibe

[English](../frameworks.md) · **Français**

Les règles de Green Vibe s'inspirent de quatre sources : le RGESN 2024 pour l'écoconception, le GR491 pour la conception responsable, le RGAA et les WCAG pour l'accessibilité, Opquast pour la qualité web. Leurs identifiants `NR-*` appartiennent au projet, mais chaque fiche indique sa provenance pour que vous puissiez revenir au texte d'origine.

| Référentiel | Sujet | Où le retrouver |
|---|---|---|
| [RGESN 2024](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Écoconception des services numériques, 78 critères | Champ `rgesn` et ligne `RGESN` de `rules` |
| [GR491](https://gr491.isit-europe.org/) | Conception responsable, de l'INR | Référence transversale du catalogue |
| RGAA 4.1 et WCAG 2.2 | Accessibilité | `NR-UX-001`, `NR-UX-009` à `NR-UX-012`, `NR-LANG-HTML-003` |
| Opquast | Qualité web | `NR-UX-006`, `NR-API-006`, `NR-LANG-HTML-003` |

## Retrouver le critère d'une règle

Le champ `origin` d'une fiche cite ses sources, et le champ `rgesn` le critère correspondant du RGESN lorsqu'il en existe un. Vous les verrez en affichant la règle :

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules NR-DATA-004
```

Ici, la dernière ligne indique : `AUTO : partial | RGESN: 7.1 | ORIGIN: INR, RGESN 7.1`.

## Une règle appliquée vaut-elle conformité ?

Non. Appliquer une règle liée à un critère vous fait avancer sur ce critère, sans prouver que votre service le respecte. Un critère du RGESN porte souvent sur l'ensemble du service, alors qu'une règle regarde un morceau de code. Pour une évaluation officielle, partez du texte du référentiel, notez la version utilisée et gardez vos preuves.

## Les guides que l'agent consulte

Certaines questions ne se règlent pas avec une règle de code : faut-il vraiment développer cette fonction ? A-t-on le droit d'annoncer ce gain ? Selon la tâche, l'agent ouvre alors l'un de ces guides, rédigés en anglais.

| Sujet | Fichier |
|---|---|
| Utilité d'un service ou d'une fonction d'IA | [Méthode des 3U](../../references/three-u.md) |
| Mesure et affirmations environnementales | [Mesure](../../references/measurement.md) |
| Choix du bon référentiel | [Critères](../../references/criteria.md) |
| Engagements sur l'IA | [Charte IA responsable](../../references/responsible-ai-charter.md) |

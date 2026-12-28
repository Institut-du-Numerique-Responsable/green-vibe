# Lire un audit d'écoconception Green Vibe

[English](../read-an-audit.md) · **Français**

L'audit de Green Vibe affiche une ligne par défaut repéré. `FAIL` signale un motif reconnu avec certitude, `REVIEW` un passage à relire avant de conclure. Chaque ligne donne aussi la règle, le fichier et l'endroit concernés, ce qui suffit en général pour aller voir le code et décider s'il faut le corriger.

## Un constat

```text
FAIL    NR-LANG-SQL-001    query_bad.sql:3  SELECT * in SQL.
REVIEW  NR-LANG-PY-003     api_bad.py:11  Loop over an ORM queryset; verify no relation access inside the body.
```

| Élément | Sens |
|---|---|
| `FAIL` | Un détecteur déterministe a reconnu le motif |
| `REVIEW` | Le passage ressemble à un défaut, mais seul le code autour permet de le dire |
| `NR-LANG-SQL-001` | Identifiant de la règle |
| `query_bad.sql:3` | Fichier et ligne |
| Fin de ligne | La note du détecteur, en anglais. Elle donne souvent ses limites |

Si vous avez besoin de plus, le JSON produit par l'audit explique comment corriger (`how`) et pourquoi la règle existe (`why`).

L'audit sait chercher 164 des 312 règles. Les autres ne se devinent pas en lisant du code : elles demandent un test, une mesure ou une relecture, que la fiche précise sur sa ligne `VERIFY`.

## Choisir quoi corriger

Commencez par les `FAIL`, qui laissent peu de place au doute, puis ouvrez les lignes `REVIEW`. L'audit signale par exemple toutes les boucles imbriquées, alors que deux petites listes parcourues ensemble ne posent aucun problème. En cas d'hésitation, `rules NR-LANG-PY-003` affiche la fiche de la règle, avec sa priorité et la façon de la vérifier.

Parmi les vrais problèmes, traitez d'abord ceux qui se trouvent dans le code que vos utilisateurs sollicitent le plus. Une requête trop large sur la page d'accueil compte davantage que la même dans un script lancé une fois par an.

Si vous gardez volontairement le code tel quel, [notez votre décision](recettes.md#noter-une-décision). Le constat ne reviendra pas à l'audit suivant, et vos collègues sauront pourquoi.

## Le bilan de l'agent

À la fin d'une intervention, l'agent reprend les règles et leur donne un statut :

| Statut | Sens |
|---|---|
| `verified` | Un contrôle a tourné et l'agent en cite la preuve |
| `failed` | L'audit a donné un `FAIL` |
| `manual_review_required` | Un `REVIEW` attend votre avis |
| `not_tested` | L'agent n'a lancé aucun contrôle pour cette règle |
| `not_applicable` | La règle ne concerne pas l'intervention |

Quand une règle est `verified`, regardez la preuve citée, qui doit être un nom de test ou une commande. Le script recopie ce que l'agent déclare et ne relance pas le contrôle à sa place. Sa seule protection est de refuser ce statut à une règle qui a encore un `FAIL`.

## Ce qu'un audit vide ne dit pas

Aucun constat signifie qu'aucun motif connu n'apparaît dans le code. D'autres défauts peuvent subsister, d'autant que l'audit ignore les chaînes et les commentaires pour la plupart des motifs.

L'audit ne fait pas non plus tourner votre application. Pour savoir ce qu'elle coûte, mesurez aussi le temps, la mémoire et les octets transférés. Le fonctionnement du moteur est décrit dans [Validateurs](validateurs.md).

# Lire un audit d'écoconception Green Vibe

[English](../read-an-audit.md) · **Français**

Un audit Green Vibe affiche une ligne par constat : un statut `FAIL` ou `REVIEW`, une règle, un fichier et une ligne. Cette page aide à trier ces constats, puis à lire le bilan de l'agent.

## Un constat

L'audit affiche une ligne par constat :

```text
FAIL    NR-LANG-SQL-001    query_bad.sql:3  SELECT * in SQL.
REVIEW  NR-LANG-PY-003     api_bad.py:11  Loop over an ORM queryset; verify no relation access inside the body.
```

| Élément | Sens |
|---|---|
| `FAIL` | Un détecteur déterministe a reconnu le motif |
| `REVIEW` | Un candidat. Lisez le code autour avant de conclure |
| `NR-LANG-SQL-001` | Identifiant de la règle |
| `query_bad.sql:3` | Fichier et ligne |
| Fin de ligne | La note du détecteur, en anglais. Elle donne souvent ses limites |

Le JSON de l'audit ajoute `how` (comment corriger) et `why` (pourquoi).

L'audit sait chercher 164 des 312 règles. Les autres demandent un test, une mesure ou une relecture, que la fiche nomme sur sa ligne `VERIFY`.

## Choisir quoi corriger

1. Traitez les `FAIL` en premier.
2. Ouvrez chaque ligne `REVIEW`. Une boucle imbriquée sur deux petites listes ne pose pas de problème.
3. Affichez la fiche de la règle si vous hésitez : `rules NR-LANG-PY-003`. Elle donne la priorité et la façon de vérifier.
4. Corrigez d'abord le code que vos utilisateurs sollicitent le plus.
5. Si vous gardez le code, [notez votre décision](recettes.md#noter-une-décision).

## Le bilan

À la fin d'une intervention, l'agent résume les règles et leur statut :

| Statut | Sens |
|---|---|
| `verified` | Un contrôle a tourné et l'agent en cite la preuve |
| `failed` | L'audit a donné un `FAIL` |
| `manual_review_required` | Un `REVIEW` attend votre avis |
| `not_tested` | L'agent n'a lancé aucun contrôle pour cette règle |
| `not_applicable` | La règle ne concerne pas l'intervention |

Regardez la preuve d'un `verified` : un nom de test ou une commande. Le script recopie ce que l'agent déclare et ne relance pas le contrôle. Il refuse seulement de passer en `verified` une règle qui a un `FAIL`.

## Limites

- Un audit sans constat veut dire qu'aucun motif connu n'apparaît. D'autres défauts peuvent rester.
- L'audit ignore les chaînes et les commentaires pour la plupart des motifs.
- L'audit ne mesure pas l'exécution. Mesurez aussi le temps, la mémoire et les octets transférés.

La page [Validateurs](validateurs.md) décrit le moteur en détail.

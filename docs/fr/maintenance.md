# Contribuer à Green Vibe

[English](../maintenance.md) · **Français**

Vous pouvez améliorer Green Vibe de plusieurs façons : corriger le moteur d'audit, proposer une règle, compléter la documentation ou sa traduction. Cette page présente les tests à lancer, ce que nous attendons d'une contribution, la façon dont sortent les versions et le lien entre ce guide et le wiki.

## Tests

La suite de tests n'a besoin de rien d'autre que Python. Lancez-la depuis la racine du dépôt :

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

| Fichier | Ce qu'il vérifie |
|---|---|
| `tests/unit/test_rules.py` | Le schéma complet des fiches, l'unicité des identifiants, la compilation de chaque motif, les familles attendues |
| `tests/unit/test_select.py` | La détection des scopes, la sélection par familles, l'exclusion des règles d'usage |
| `tests/unit/test_audit.py` | Les fixtures non conformes déclenchent les règles attendues et les conformes ne déclenchent rien ; les statuts `FAIL` et `REVIEW` ; le masquage |
| `tests/unit/test_lang_catalogs.py` | Une fixture non conforme par langage et framework déclenche les règles attendues, les fixtures Go et Rust conformes n'en déclenchent aucune ; les gardes de fichier et `in_loop` ; la sélection par framework détecté (React et Solid) ; le temps linéaire (aucun `^\s` dans les motifs, gros blocs masqués dans chaque langage) |
| `tests/unit/test_report.py` | Les statuts normalisés ; `verified` exige une preuve et un `FAIL` ne peut pas être écarté ; le bilan n'affirme aucun effet environnemental non mesuré |
| `tests/unit/test_docs.py` | Les traductions, les liens et le nombre de règles de ce guide |
| `tests/integration/test_pipeline.py` | L'enchaînement complet, de `select` au bilan, la ligne de commande et le hook (entrées propres, silence, fail-open) |

Si vous modifiez le catalogue ou le moteur, toute la suite doit passer et `rules/index.json` doit être régénéré avec `python3 validators/green-vibe index`.

## Contribution

Ce que nous demandons tient surtout à une exigence : qu'on puisse vérifier d'où vient une règle et ce que vaut sa détection.

1. Une fiche comporte tous les champs décrits dans [regles.md](regles.md). Son contenu est en anglais, comme la documentation principale ; la traduction française suit dans `docs/fr/`, `README.fr.md`, `evals/README.fr.md` et `CHANGELOG.fr.md`.
2. Une règle automatisable explique les limites de son détecteur dans `note`. Elle arrive avec une fixture conforme, une fixture non conforme et un test.
3. La provenance (`origin`) est obligatoire. Sans référence vérifiable, la contribution reste à l'état de brouillon jusqu'à sa validation par l'INR.
4. Une fiche ne contient d'affirmation environnementale que si elle repose sur une mesure.
5. Le code (validateurs, hook, tests) n'utilise que la bibliothèque standard et vient avec ses tests. Un hook reste fail-open : une erreur de sa part ne doit jamais bloquer l'utilisateur.

## Cycle de version

Green Vibe suit SemVer, dans `VERSION` et dans le champ `version` de `plugin.json`. Une correction incrémente le patch, l'ajout de règles le numéro mineur, un changement de schéma le numéro majeur. `CHANGELOG.md` et `CHANGELOG.fr.md` sont mis à jour à chaque version, et rien n'est publié sans l'accord explicite de l'INR.

## Documentation et wiki

Les pages que vous lisez dans le wiki GitHub sont une copie du dossier `docs/`. Faites vos modifications dans le dépôt, car la copie suivante écrase tout ce qui aurait été changé dans le wiki.

Chaque page existe dans les deux langues et figure dans la liste `PAGES` de `scripts/publish-wiki.py`. Le test `tests/unit/test_docs.py` refuse une traduction manquante, un lien cassé ou un nombre de règles périmé. Après une fusion, un mainteneur met le wiki à jour :

```bash
python3 scripts/publish-wiki.py          # liste les pages
python3 scripts/publish-wiki.py --push   # remplace le contenu du wiki
```

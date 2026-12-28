# Commandes d'audit Green Vibe à copier

[English](../recipes.md) · **Français**

Lancez ces commandes depuis la racine de votre projet, après une [installation](installation.md) en portée utilisateur. Vous pouvez aussi demander la même chose à Vibe avec vos mots.

```bash
GV="$HOME/.vibe/plugins/green-vibe"
```

## Auditer un dossier

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Le terminal affiche une ligne par constat, le fichier reçoit le détail en JSON.

## Auditer les fichiers modifiés

```bash
git diff --name-only -z --diff-filter=ACMR | xargs -0 python3 "$GV/validators/green-vibe" audit > /tmp/gv-audit.json
```

## Lire des règles

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004    # une règle
python3 "$GV/validators/green-vibe" rules lang-python    # un langage
python3 "$GV/validators/green-vibe" rules data           # une famille
```

## Savoir quelles règles concernent un dossier

```bash
python3 "$GV/validators/green-vibe" select src/ --family ai
```

`--family` ajoute une famille que les fichiers ne laissent pas deviner. `stats` liste les noms de familles.

## Produire un bilan

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json --intervention "Pagination de /orders" --mode discret
```

Remplacez `discret` par `pedagogique` ou `audit` pour plus de détail. Ajoutez `--json` pour garder le rapport complet.

## Déclarer une vérification

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json \
  --selected NR-DATA-004 \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Pagination de /orders"
```

Déclarez un contrôle que vous avez lancé et qui passe.

## Arrêter un script sur un `FAIL`

L'audit sort avec le code `0`, avec ou sans constat. Pour bloquer, lisez son JSON :

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
python3 -c 'import json,sys; sys.exit(any(f["status"] == "FAIL" for f in json.load(open("/tmp/gv-audit.json"))["findings"]))'
```

La seconde commande sort avec le code `1` s'il reste un `FAIL`.

## Noter une décision

Créez `.green-vibe/decisions.md` à la racine de votre projet :

```text
NR-LANG-SQL-001  scripts/export.sql  ACCEPTED  export complet voulu
NR-BACK-001      src/client.py       TODO      ajouter un timeout
```

`ACCEPTED` masque le constat pour cette règle et ce fichier, dans les réponses de l'agent comme dans la commande `audit`, qui indique combien de constats elle a masqués. `TODO` le laisse visible. Écrivez le chemin tel que l'audit l'affiche, et lancez l'audit depuis la racine de votre projet.

Pour exclure des chemins entiers, comme des fichiers de test, écrivez une expression régulière par ligne dans `.green-vibe/ignore`.

## Suivre un projet dans le temps

```bash
python3 "$GV/validators/green-vibe" score src/
```

Le score pondère chaque constat selon sa priorité et rapporte le total à 1 000 lignes de code. Comparez-le à celui du mois dernier, sur le même dossier. Un score en baisse signale moins de motifs connus : mesurez les requêtes, les octets et le temps CPU pour prouver un gain.

## Raccourcir les sorties

```bash
export GREEN_VIBE_LEAN=report,audit
```

`report` réduit le bilan à une ligne et `audit` fait taire le hook. La détection ne change pas. `all` active les deux.

## Suspendre la mise à jour automatique

```bash
touch ~/.vibe/.green-vibe/no-autoupdate
```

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

L'agent lit ce fichier avant de vous relayer un constat. La commande `audit` ne le lit pas et affiche toujours le constat.

## Suspendre la mise à jour automatique

```bash
touch ~/.vibe/.green-vibe/no-autoupdate
```

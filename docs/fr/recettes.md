# Commandes d'audit Green Vibe à copier

[English](../recipes.md) · **Français**

Voici les commandes Green Vibe pour auditer du code, consulter des règles, produire un bilan ou suivre un projet dans le temps. Elles se lancent depuis la racine de votre projet et supposent une [installation](installation.md) en portée utilisateur. Vous pouvez aussi demander la même chose à Vibe avec vos mots.

La plupart utilisent cette variable, à définir une fois par terminal :

```bash
GV="$HOME/.vibe/plugins/green-vibe"
```

## Auditer un dossier

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Les constats s'affichent dans le terminal, une ligne chacun, pendant que le détail part en JSON dans le fichier.

## Auditer les fichiers modifiés

Avant un commit, il est plus rapide de ne regarder que ce que vous venez de changer :

```bash
git diff --name-only -z --diff-filter=ACMR | xargs -0 python3 "$GV/validators/green-vibe" audit > /tmp/gv-audit.json
```

## Lire des règles

Vous pouvez demander une règle précise, celles d'un langage ou toute une famille :

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004    # une règle
python3 "$GV/validators/green-vibe" rules lang-python    # un langage
python3 "$GV/validators/green-vibe" rules data           # une famille
```

## Savoir quelles règles concernent un dossier

```bash
python3 "$GV/validators/green-vibe" select src/ --family ai
```

`--family` ajoute une famille que les fichiers ne laissent pas deviner, ici l'IA. La commande `stats` donne la liste des noms possibles.

## Produire un bilan

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json --intervention "Pagination de /orders" --mode discret
```

Le mode `discret` va à l'essentiel ; `pedagogique` et `audit` en disent davantage. Ajoutez `--json` pour conserver le rapport complet.

## Déclarer une vérification

Une règle n'est marquée comme vérifiée que si vous en donnez la preuve, par exemple le test qui la couvre :

```bash
python3 "$GV/validators/green-vibe" report --audit /tmp/gv-audit.json \
  --selected NR-DATA-004 \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Pagination de /orders"
```

Le script vous croit sur parole. Ne déclarez donc qu'un contrôle que vous avez lancé et qui passe.

## Arrêter un script sur un `FAIL`

L'audit informe sans bloquer : il sort avec le code `0`, qu'il trouve des défauts ou non. Pour interrompre une CI ou un script, il faut lire son JSON :

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
python3 -c 'import json,sys; sys.exit(any(f["status"] == "FAIL" for f in json.load(open("/tmp/gv-audit.json"))["findings"]))'
```

La seconde commande sort avec le code `1` s'il reste un `FAIL`.

## Noter une décision

Quand vous décidez de garder un code signalé, ou de le corriger plus tard, écrivez-le dans `.green-vibe/decisions.md`, à la racine du projet :

```text
NR-LANG-SQL-001  scripts/export.sql  ACCEPTED  export complet voulu
NR-BACK-001      src/client.py       TODO      ajouter un timeout
```

`ACCEPTED` masque le constat pour cette règle et ce fichier, dans les réponses de l'agent comme dans la commande `audit`, qui indique combien de constats elle a masqués. `TODO` le laisse visible jusqu'à la correction.

Le chemin doit être écrit tel que l'audit l'affiche, ce qui suppose de toujours lancer l'audit depuis la racine du projet. Pour exclure des chemins entiers, comme des fichiers de test, écrivez une expression régulière par ligne dans `.green-vibe/ignore`.

## Suivre un projet dans le temps

```bash
python3 "$GV/validators/green-vibe" score src/
```

Le score pondère chaque constat selon sa priorité et rapporte le total à 1 000 lignes de code. Comparez-le à celui du mois dernier, sur le même dossier. S'il baisse, votre code contient moins de motifs connus ; pour prouver un gain réel, mesurez les requêtes, les octets et le temps CPU.

## Raccourcir les sorties

```bash
export GREEN_VIBE_LEAN=report,audit
```

`report` réduit le bilan à une ligne et `audit` fait taire le hook ; `all` active les deux. La détection, elle, ne change pas.

## Suspendre la mise à jour automatique

```bash
touch ~/.vibe/.green-vibe/no-autoupdate
```

Supprimez ce fichier pour la rétablir.

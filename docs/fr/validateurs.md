# Les validateurs de Green Vibe : CLI, moteur d'audit et hook

[English](../validators.md) · **Français**

Les validateurs de Green Vibe sont un outil en ligne de commande, écrit en Python sans aucune dépendance. C'est lui qui sélectionne les règles, audite les fichiers, calcule le score et produit le bilan, que l'appel vienne de Vibe ou de votre terminal. Cette page sert de référence pour ses commandes et son moteur.

## Commandes

Tout passe par `validators/green-vibe`, qui ne demande pas d'installation.

| Commande | Rôle |
|---|---|
| `select <paths> [--family f]` | Analyse le contexte, puis renvoie les familles et les règles sélectionnées |
| `rules <filtre>` | Affiche les fiches en version compacte (what/why/how/verify/auto/origin) |
| `audit <paths> [--decisions f] [--ignore f]` | Audite les fichiers et renvoie des constats `FAIL` ou `REVIEW` par fichier:ligne, en tenant compte du registre de décisions et de la liste d'exclusion |
| `score <paths> [--json] [--decisions f] [--ignore f]` | Calcule la densité pondérée de constats pour 1000 lignes de code |
| `report --audit f [--selected ids] [--verified R=preuve] [--mode m]` | Produit les résultats normalisés et le bilan pédagogique |
| `index [--out f]` | Régénère `rules/index.json` (ou `f`) |
| `stats` | Affiche les statistiques du catalogue |

Le JSON sort sur stdout. `audit` résume en plus chaque constat sur stderr, ce qui permet de lire les résultats tout en redirigeant le JSON vers un fichier. Les commandes sortent avec le code 0, qu'il y ait des constats ou non, car l'audit informe et ne bloque pas. Seule une commande mal écrite, avec une option inconnue par exemple, renvoie le code 2.

Quelques options demandent une précision :

- `--root DIR` se place avant la sous-commande et indique la racine de Green Vibe, détectée automatiquement par défaut. `stats` ignore cette option.
- `select --family f` peut être répétée : `--family ai --family infra`.
- `rules` filtre sur une partie de l'identifiant ou de la famille (`rules data`, `rules NR-DATA-004`). Sans argument, il liste tout le catalogue.
- `report --selected` attend des identifiants **séparés** : `--selected NR-A NR-B`. Entre guillemets, `"NR-A NR-B"` serait lu comme un seul identifiant. Sans cette option, le rapport porte sur les règles qui ont au moins un constat.
- `report --json` renvoie le rapport complet (résultats, constats, bilan) au lieu du seul texte du bilan.

La variable `GREEN_VIBE_LEAN` allège les sorties sans toucher à la détection : `report` réduit le bilan à une ligne, `audit` rend le hook silencieux, `all` ou `1` font les deux.

## Moteur d'audit

L'audit procède en quatre étapes.

1. **Énumération.** Il retient les fichiers que couvrent les 25 catalogues (Python, JS/TS, Java, Go, Rust, PHP, Ruby, C#, Kotlin, Swift, C/C++, Scala, Julia, Nim, Zig, SQL, HTML/CSS, shell, Vue, Svelte, Astro…) et écarte les dossiers habituels (`.git`, `node_modules`, `dist`, `__pycache__`...).
2. **Masquage.** Les chaînes et les commentaires sont remplacés par des espaces, en conservant les positions. Un mauvais exemple cité dans une docstring ne déclenche donc rien. Le shebang des scripts shell est préservé.
3. **Recherche.** Les expressions régulières de chaque règle, compilées une seule fois, s'appliquent selon le type de fichier (`scope`). Les gardes `exclude_file` (texte masqué), `exclude_import` et `require_file` (texte brut) écartent les cas déjà traités, et `in_loop` ne garde que ce qui se trouve dans le corps d'une boucle, d'après l'indentation. Deux contrôles se prêtent mal à une expression régulière et sont écrits en code : l'imbrication de boucles et la présence de `set -euo pipefail` en tête de script.
4. **Statuts.** Un détecteur déterministe (`automation: full`) donne un `FAIL`. Tous les autres, détecteurs écrits en code compris, donnent un `REVIEW`. Chaque constat porte la `note` qui décrit les limites du détecteur.

## Registre de décisions et liste d'exclusion

`audit` et `score` lisent par défaut deux fichiers dans le répertoire de travail.

`.green-vibe/decisions.md` contient une décision par ligne, sous la forme `NR-XXX  chemin/fichier  ACCEPTED|TODO  raison`. `ACCEPTED` masque le constat pour cette règle et ce fichier seulement ; `TODO` le laisse visible. Quand des constats ont été masqués, le JSON d'audit en donne le nombre (`hidden_by_decisions`) et le chemin du registre.

`.green-vibe/ignore` contient un motif `grep -E` par ligne. Les fichiers correspondants sont exclus après l'expansion des répertoires, ce qui convient aux suites de tests et aux catalogues de règles.

Les options `--decisions` et `--ignore`, ou les variables `GREEN_VIBE_DECISIONS` et `GREEN_VIBE_IGNORE`, désignent d'autres emplacements.

## Score

`score <paths>` pondère chaque constat par la priorité de sa règle (high=3, medium=2, low=1) et rapporte le total à 1000 lignes de code analysées. Avec `--json`, il tient sur une ligne, pratique à conserver dans un historique.

Le score compte des motifs connus, pas des joules. Il se compare d'une exécution à l'autre, jamais à zéro, et mérite d'être confronté à une mesure à l'exécution.

## Statuts normalisés (rapport)

| Statut | Attribué quand |
|---|---|
| `verified` | La règle est passée par `--verified RULE=preuve`, et aucun constat `FAIL` ne la vise. Une simple déclaration ne suffit pas |
| `failed` | Un constat `FAIL` est confirmé |
| `manual_review_required` | Un constat `REVIEW` reste à trancher |
| `not_tested` | La règle s'applique, mais aucun contrôle n'a été exécuté |
| `not_applicable` | La règle est hors du périmètre de l'intervention, avec la raison |

Pour qu'on puisse revenir sur un résultat, le rapport conserve l'identifiant et la version de chaque règle, son statut, la méthode de vérification (`verify.method`), les preuves (fichier:ligne ou test), les limites (`limits`) et un horodatage. Les constats bruts restent dans le champ `findings` du JSON.

## Hook post-edit

Le fichier `ai.mistral.vibe/hooks.toml` déclare un hook `post_tool` sur `write_file|edit`. Après chaque écriture, Vibe exécute `post_edit.py` avec le contenu ajouté. Le hook n'audite que ce passage, pas le fichier entier, et transmet les candidats au modèle par `additional_context`.

Il reste silencieux s'il n'a rien à signaler, laisse passer l'écriture en cas d'erreur (fail-open) et s'arrête au bout de 20 s. Pour le désactiver, supprimez `hooks.toml` de la copie installée ; pour le faire taire seulement, définissez `GREEN_VIBE_LEAN=audit`.

## Limites documentées

L'audit statique produit des **candidats**. Même un `FAIL` confirme la présence d'un motif, sans garantir que le code pose un problème dans votre contexte.

Le masquage évite des faux positifs, mais il rend aussi invisibles les motifs placés dans des littéraux. C'est un choix assumé. La détection du SQL construit par concaténation s'appuie par exemple sur la façon dont la chaîne est assemblée, et non sur son contenu ; elle donne un `REVIEW`.

Enfin, les validateurs ne font aucune mesure environnementale. Le temps, la mémoire et les octets se mesurent dans les tests du projet audité.

## Organisation des modules

```
validators/green_vibe/
├── cli.py         dispatch argparse : select, rules, audit, score, report, index, stats
├── rules.py       charge rules/core/*.json, rules/lang/*.json, usage.json, tokens.json
├── context.py     énumération des fichiers, table EXT_SCOPES, détection de frameworks, sélection des familles
├── audit.py       masquage par langage, compilation regex, gardes de fichier, détecteurs spéciaux,
│                  audit_files(paths, rules, ignore_patterns), audit_text(texte, fichier, rules)
├── decisions.py   load_decisions(chemin) -> {(règle, fichier): statut}
│                  load_ignore_patterns(chemin) -> [re.Pattern]
│                  filter_findings(constats, décisions) -> (conservés, nb_masqués)
└── report.py      results_from_audit, mark_verified, bilan (avec lean_on("report")), render_report
```

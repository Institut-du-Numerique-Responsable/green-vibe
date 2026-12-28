# Les validateurs de Green Vibe : CLI, moteur d'audit et hook

[English](../validators.md) · **Français**

Les validateurs de Green Vibe forment un outil en ligne de commande, en Python et sans dépendance. Il sélectionne les règles, audite les fichiers, calcule un score et produit le bilan. Cette page décrit aussi le registre de décisions, le mode économe, les statuts et le hook.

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
├── report.py      results_from_audit, mark_verified, bilan (avec lean_on("report")), render_report
└── detectors/     détecteurs spéciaux (shebang_strict, nested_loops)
```

## Vue d'ensemble

Un CLI unique (`validators/green-vibe`), Python stdlib, aucune installation :

| Commande | Rôle |
|---|---|
| `select <paths> [--family f]` | Analyse du contexte, familles, règles sélectionnées |
| `rules <filtre>` | Vue compacte des fiches (what/why/how/verify/auto/origin) |
| `audit <paths> [--decisions f] [--ignore f]` | Audit statique : constats `FAIL`/`REVIEW` par fichier:ligne, en honorant le registre de décisions et la liste d'exclusion |
| `score <paths> [--json] [--decisions f] [--ignore f]` | Densité de constats pondérée pour 1000 lignes de code |
| `report --audit f [--selected ids] [--verified R=preuve] [--mode m]` | Résultats normalisés + bilan pédagogique |
| `index [--out f]` | Régénère `rules/index.json` (ou `f`) |
| `stats` | Statistiques du catalogue |

Options et comportements communs :

- `--root DIR` (avant la sous-commande) : racine Green Vibe à utiliser ;
  autodétectée par défaut. `stats` ignore cette option.
- `select --family f` est répétable (`--family ai --family infra`).
- `rules` filtre par sous-chaîne d'ID ou de famille (`rules data`,
  `rules NR-DATA-004`) ; sans argument, liste tout le catalogue.
- `audit --decisions` / `--ignore` pointent vers le registre de décisions et
  la liste d'exclusion ; par défaut `.green-vibe/decisions.md` et
  `.green-vibe/ignore` dans le répertoire de travail, ou
  `$GREEN_VIBE_DECISIONS` / `$GREEN_VIBE_IGNORE`.
- `report --json` sort le rapport complet (résultats, constats, bilan) au lieu
  du seul bilan texte. Sans `--selected`, le rapport porte sur les règles qui
  ont au moins un constat.
- `--selected` attend des IDs **séparés** : `--selected NR-A NR-B`. Une chaîne
  entre guillemets `"NR-A NR-B"` est lue comme un seul ID.
- Sorties : JSON sur stdout ; `audit` résume aussi chaque constat sur stderr.
  Toutes les commandes sortent en code 0, constats ou non : l'audit informe,
  il ne bloque pas.
- Mode économe : `GREEN_VIBE_LEAN=report` remplace le bilan par un résumé
  d'une ligne ; `audit` rend le hook post-edit silencieux ; `all` ou `1`
  désactive tout. La détection et les constats restent actifs.

## Moteur d'audit

L'audit procède en quatre étapes.

1. **Énumération** : fichiers des 25 catalogues (Python, JS/TS, Java, Go,
   Rust, PHP, Ruby, C#, Kotlin, Swift, C/C++, Scala, Julia, Nim, Zig, SQL,
   HTML/CSS, shell, Vue, Svelte, Astro…), exclusions standard (`.git`,
   `node_modules`, `dist`, `__pycache__`...).
2. **Masquage** : chaînes et commentaires remplacés par des espaces (positions
   préservées) avant tout matching : le moteur ignore ainsi un anti-pattern
   cité dans un littéral ou une docstring. Le shebang des scripts shell est préservé.
3. **Matching** : regex par règle, compilées une fois, scoping par type de
   fichier (`scope`), gardes de fichier (`exclude_file` sur le texte masqué,
   `exclude_import` / `require_file` sur le texte brut), garde `in_loop`
   (constat gardé seulement dans le corps d'une boucle, par indentation) ; détecteurs spéciaux en code pour les contrôles plus
   propres qu'une regex (imbrication de boucles par indentation, `set -euo
   pipefail` en en-tête de script).
4. **Statuts** : `FAIL` pour les détecteurs déterministes (`automation: full`),
   `REVIEW` pour les candidats, détecteurs spéciaux compris. Chaque constat
   porte la `note` qui décrit les limites du détecteur.

## Statuts normalisés (rapport)

Le rapport attribue un statut par règle selon ces conditions.

| Statut | Attribution |
|---|---|
| `verified` | uniquement via `--verified RULE=preuve`, jamais depuis une déclaration ; jamais si un constat FAIL existe |
| `failed` | constat FAIL confirmé |
| `manual_review_required` | constat REVIEW à trancher |
| `not_tested` | règle applicable sans contrôle exécuté |
| `not_applicable` | règle hors périmètre de l'intervention, avec raison |

## Traçabilité

Le rapport embarque : identifiant et version de chaque règle, statut, méthode
de vérification (`verify.method`), preuves (fichier:ligne ou test), limites
(`limits`), horodatage. Les constats bruts sont conservés dans le JSON du
rapport (`findings`).

## Hook post-edit

`ai.mistral.vibe/hooks.toml` déclare un hook `post_tool` sur `write_file|edit` :
Vibe exécute `post_edit.py` après chaque écriture, avec le contenu ajouté.
Le hook n'audite que ce qui a été écrit (pas le fichier entier), et rend les
candidats au modèle via `additional_context`. Silence si rien à signaler,
fail-open sur toute erreur, timeout 20 s. Désactivation : supprimer
`hooks.toml` de la copie installée. `GREEN_VIBE_LEAN=audit` rend sa sortie
silencieuse.

## Registre de décisions et liste d'exclusion

`audit` et `score` lisent deux fichiers depuis la racine du projet par défaut :

- `.green-vibe/decisions.md` : une décision par ligne :
  `NR-XXX  chemin/fichier  ACCEPTED|TODO  raison`. `ACCEPTED` masque le constat
  pour cette règle et ce fichier seuls ; `TODO` reste visible (une dette assumée
  n'est pas une exemption). Le JSON d'audit rapporte `hidden_by_decisions` et
  le chemin du registre quand des constats ont été masqués.
- `.green-vibe/ignore` : un motif grep -E par ligne ; les fichiers correspondants
  sont exclus du scan après expansion des répertoires (suites de tests, catalogues
  de règles). Surchargez les deux par `--decisions` / `--ignore` ou les variables
  `GREEN_VIBE_DECISIONS` / `GREEN_VIBE_IGNORE`.

## Score

`score <paths>` compte les constats, les pondère par priorité de règle
(high=3, medium=2, low=1) et rapporte la densité pour 1000 lignes de code
scannées. `--json` affiche une ligne pour l'historisation. Un score compte des
motifs connus, pas des joules : comparez les exécutions dans le temps, jamais
à zéro, et confrontez la densité à une mesure d'exécution réelle.

## Limites documentées

Ces limites accompagnent chaque résultat d'audit.

- L'audit statique produit des **candidats** ; `FAIL` = motif déterministe
  confirmé, jamais une certitude sémantique.
- Le masquage protège des faux positifs mais rend invisibles les motifs dans
  les littéraux (choix assumé) ; la détection SQL par concaténation matche le
  motif de construction, pas le contenu masqué (statut REVIEW).
- Aucune mesure environnementale n'est faite par le validateur : les mesures
  (temps, mémoire, octets) appartiennent aux tests du projet audité.

# Architecture de Green Vibe

[English](../architecture.md) · **Français**

Green Vibe se compose de deux parties : un socle de règles, qui ne dépend pas de Mistral Vibe, et un adaptateur qui l'y relie. Cette séparation permettra de réutiliser les règles avec d'autres agents. La page présente les dossiers, le trajet des données et les raisons de chaque choix technique.

## Vue d'ensemble

```text
green-vibe/
├── plugin.json                    Manifeste Agent Plugins 1.0 (namespace greenVibe)
├── skills/green-vibe/SKILL.md     Entrée du modèle : pipeline, disciplines, bilan
├── rules/                         SOCLE COMMUN (sans dépendance Vibe)
│   ├── index.json                 Index compact (1 ligne par règle, généré)
│   ├── core/*.json                13 familles transversales (128 règles)
│   ├── lang/*.json                19 langages + 6 frameworks (129 règles)
│   ├── usage.json                 25 pratiques d'usage de Vibe
│   └── tokens.json                30 règles NR-TOK de sobriété des tokens
├── references/                    3U, mesure, critères, charte IA
├── validators/
│   ├── green-vibe                 Lanceur CLI (aucune installation)
│   └── green_vibe/
│       ├── cli.py                 Dispatch des commandes : select, rules, audit, score, report, index, stats
│       ├── rules.py               Chargement du catalogue et génération de l'index
│       ├── context.py             Énumération des fichiers, détection de scopes, sélection des familles
│       ├── audit.py               Moteur d'audit (masquage, matching regex, détecteurs spéciaux)
│       ├── decisions.py           Registre de décisions (.green-vibe/decisions.md) et liste d'exclusion
│       └── report.py              Statuts normalisés, mode économe, rendu du bilan pédagogique
├── ai.mistral.vibe/
│   ├── hooks.toml                 Hook post_tool (audit de l'écrit, fail-open)
│   ├── hooks/post_edit.py         Implémentation du hook (honore GREEN_VIBE_LEAN=audit)
│   └── knowledge/nr-referentiels/ Entrée knowledge (routage référentiels)
├── scripts/                       install.sh, auto_update.sh (hook post_agent), publish-wiki.py
├── tests/                         unit + integration + fixtures (fixtures/lang/ par langage)
├── evals/                         Scénarios de démonstration
└── docs/                          Documentation anglaise (français dans docs/fr/)
```

## Socle commun et adaptateur

Le **socle** tient dans `rules/` et `references/`. Ses fiches ne mentionnent pas l'agent, à l'exception de `rules/usage.json` et `rules/tokens.json`, propres à chaque assistant. On peut l'extraire tel quel pour en faire un référentiel de Numérique Responsable commun à plusieurs agents de code.

L'**adaptateur** réunit `skills/`, `ai.mistral.vibe/` et `validators/`. Il porte ce qui est lié à Vibe : l'enchaînement des étapes, les hooks et la forme du bilan.

## Flux de données

```text
fichiers du projet ──> select ──> IDs de règles retenues ─┐
         │                                                ├──> report ──> bilan
         └──────────> audit ──> constats FAIL/REVIEW ─────┘      (texte ou --json)
                      │    ▲                              GREEN_VIBE_LEAN=report -> résumé 1 ligne
                      │    └─ .green-vibe/decisions.md (ACCEPTED masque, TODO reste visible)
                      │    └─ .green-vibe/ignore (motifs de chemins exclus)
                      └─ score (densité pondérée pour 1000 lignes, --json pour l'historique)
                                    ▲
écriture Vibe (write_file|edit) ──> hook post_edit.py ──> additional_context
                                    GREEN_VIBE_LEAN=audit -> silence
```

`select` et `audit` écrivent leur JSON sur **stdout**. `audit` ajoute un résumé lisible sur **stderr**, ce qui laisse intact le JSON que vous redirigez vers un fichier.

`audit` et `score` cherchent `.green-vibe/decisions.md` et `.green-vibe/ignore` dans le répertoire de travail, sauf si vous indiquez un autre chemin avec `--decisions` et `--ignore` ou les variables `GREEN_VIBE_DECISIONS` et `GREEN_VIBE_IGNORE`. Si le registre a masqué des constats, le JSON contient `hidden_by_decisions` et `decisions_file`.

`report` part de ce JSON et n'accorde `verified` qu'aux règles passées avec `--verified RULE=preuve`. `GREEN_VIBE_LEAN=report` réduit son bilan à une ligne.

Le hook réutilise le même moteur, mais sur le seul contenu que l'écriture vient d'ajouter. `GREEN_VIBE_LEAN=audit` (ou `all`/`1`) le rend silencieux.

## Choix de conception

| Choix | Raison |
|---|---|
| Plugin au format Agent Plugins 1.0 | C'est le format natif de Vibe (skills, hooks, knowledge), en accord avec la proposition de l'INR |
| Index JSON et sélection déterministe | La sélection doit être rapide, explicable et reproductible, ce qu'un RAG ne garantit pas |
| Validateurs en Python, bibliothèque standard | Aucune dépendance, une exécution possible partout et des tests simples |
| Cinq statuts, dont `verified` réservé | Déclarer n'est pas vérifier : la preuve est le contrôle exécuté |
| Registre de décisions et liste d'exclusion dans la CLI | Un constat écarté ne doit pas revenir à chaque exécution ; l'audit indique combien il en a masqués |
| Score pondéré | Une densité pour 1000 lignes se suit dans le temps ; elle compte des motifs, pas des joules |
| Mode économe (`GREEN_VIBE_LEAN`) | Une sortie verbeuse coûte des tokens, autant la couper une fois les règles connues |
| Hook `post_tool` fail-open | L'audit a lieu à chaque écriture sans jamais bloquer le travail |
| Bilan décrit dans SKILL.md et rendu par `report` | L'explication est obligatoire, mais elle s'appuie sur des résultats réels |
| Masquage des chaînes et des commentaires | Moins de faux positifs : du code cité dans un littéral ne s'exécute pas |

## Capacités Vibe utilisées

Le plugin s'appuie seulement sur ce que Vibe propose nativement.

| Capacité | Classe | Usage |
|---|---|---|
| Skills natifs + plugins Agent Plugins 1.0 | native (vérifiée) | distribution, entrée du pipeline |
| Hooks `post_tool` (`additional_context`) | native (vérifiée) | audit automatique de l'écrit |
| Knowledge `KNOWLEDGE.md` | native (présence vérifiée ; sémantique d'injection vérifiée à l'installation) | routage référentiels |
| Bash + outils fichiers | native | exécution des validateurs |
| Hook `post_agent` | native (documentée) | mise à jour automatique, au plus une vérification par jour ; le bilan reste porté par le SKILL, car forcer une relance coûte un tour complet |
| Hook `UserPromptSubmit` | indisponible | pas de cache de contexte avant envoi du prompt |
| RAG vectoriel | indisponible (et non voulu) | sélection déterministe par index |

## Intégration produit (pour les équipes Mistral)

Cette section s'adresse à l'équipe produit de Vibe et sert de dossier d'intégration pour un éventuel travail commun. L'architecture a été pensée pour qu'une adoption native demande le moins d'effort possible.

1. **Aucun code à changer.** Le plugin fonctionne avec Vibe tel qu'il est ; l'installer revient à copier un répertoire.
2. **Un contenu extractible.** `rules/` et `references/` forment un socle autonome, en JSON documenté. Il peut servir à une intégration native (skill proposé à l'onboarding, base d'un mode audit) ou à un référentiel partagé entre assistants.
3. **Des droits clairs.** Le code est sous Apache-2.0, le contenu sous CC BY 4.0, et l'INR en est l'auteur.
4. **Aucun service externe.** Il n'y a ni télémétrie ni dépendance pip ou npm, et l'audit ne fait aucun appel réseau. Le hook de mise à jour lance `git fetch` sur le dépôt source au plus une fois par jour. Les deux hooks ont un délai maximal explicite et sont fail-open.
5. **Des canaux possibles** (voir la proposition de l'INR, niveaux 1 à 3) : une page de la documentation de Vibe qui référence le plugin, le registre de plugins, puis à terme un skill de Numérique Responsable proposé par défaut, avec des pratiques d'usage écrites ensemble.

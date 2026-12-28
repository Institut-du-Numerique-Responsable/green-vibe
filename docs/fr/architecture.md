# Architecture de Green Vibe

[English](../architecture.md) · **Français**

Green Vibe sépare un socle de règles, sans dépendance à Vibe, de l'adaptateur qui le relie à Mistral Vibe. Cette page décrit les dossiers, le flux de données et les choix qui les justifient.

## Vue d'ensemble

Le dépôt sépare le socle de règles de l'adaptateur Vibe.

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
│       ├── report.py              Statuts normalisés, mode économe, rendu du bilan pédagogique
│       └── detectors/           Détecteurs spéciaux (shebang, boucles imbriquées)
├── ai.mistral.vibe/
│   ├── hooks.toml                 Hook post_tool (audit de l'écrit, fail-open)
│   ├── hooks/post_edit.py         Implémentation du hook (honore GREEN_VIBE_LEAN=audit)
│   └── knowledge/nr-referentiels/ Entrée knowledge (routage référentiels)
├── scripts/                       install.sh, auto_update.sh (hook post_agent), publish-wiki.py
├── tests/                         unit + integration + fixtures (fixtures/lang/ par langage)
├── evals/                         Scénarios de démonstration
└── docs/                          Documentation anglaise (français dans docs/fr/)
```

## Flux de données

Les commandes s'enchaînent ainsi, du choix des règles au bilan.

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

- `select` et `audit` écrivent leur JSON sur **stdout** ; `audit` résume en
  plus chaque constat sur **stderr** (lisible par l'humain, n'altère pas le
  JSON redirigé).
- `audit` et `score` lisent `.green-vibe/decisions.md` et `.green-vibe/ignore`
  depuis le répertoire de travail par défaut (surcharge par `--decisions` /
  `--ignore` ou `GREEN_VIBE_DECISIONS` / `GREEN_VIBE_IGNORE`). Quand le
  registre masque des constats, le JSON d'audit porte `hidden_by_decisions`
  et `decisions_file`.
- `report` lit le JSON d'audit et n'attribue `verified` qu'aux règles passées
  par `--verified RULE=preuve`. `GREEN_VIBE_LEAN=report` remplace le bilan
  complet par un résumé en une ligne.
- Le hook réutilise le moteur d'audit sur le seul contenu ajouté par
  l'écriture. `GREEN_VIBE_LEAN=audit` (ou `all`/`1`) le rend silencieux.

## Socle commun / adaptateur

La séparation demandée pour la mutualisation future est explicite :

- **Socle commun NR** : `rules/` + `references/`. Zéro dépendance envers Vibe,
  zéro référence à l'agent dans les fiches (sauf `rules/usage.json` et `rules/tokens.json`, propre à
  chaque assistant). Ce répertoire est extractible tel quel vers un
  référentiel NR commun à plusieurs agents de code.
- **Adaptateur Vibe** : `skills/`, `ai.mistral.vibe/`, `validators/`. Il encode
  le pipeline, les hooks et le bilan propre à Vibe.

## Choix de conception

Chaque choix répond à une contrainte explicite.

| Choix | Raison |
|---|---|
| Plugins Agent Plugins 1.0 | Format natif Vibe (skills + hooks + knowledge) ; aligne la proposition INR |
| Index JSON + sélection déterministe | Pas de RAG : la sélection doit être rapide, explicable, reproductible |
| Python stdlib pour les validateurs | Aucune dépendance, exécutable partout, testable |
| 5 statuts avec `verified` réservé | Anti « déclaration = conformité » : la preuve est le contrôle exécuté |
| Registre de décisions + liste d'exclusion dans le CLI | Un constat écarté ne doit pas revenir à chaque exécution ; l'audit indique combien il en a masqués |
| Commande score pondérée | Densité pour 1000 lignes, historisable ; compte des motifs, pas des joules |
| Mode économe (`GREEN_VIBE_LEAN`) | La sortie verbeuse coûte des tokens : couper `report`/`audit`/`all` une fois les règles connues |
| Hook post_tool fail-open | Garantie d'audit sans jamais bloquer le travail |
| Bilan dans le SKILL + rendu par `report` | La pédagogie est obligatoire mais fondée sur les résultats réels |
| Masquage chaînes/commentaires avant détection | Faux positifs : le code mort dans un littéral n'est pas du code |

## Capacités Vibe utilisées

Le plugin n'utilise que des capacités natives de Vibe.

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

L'objectif de cette architecture est de rendre l'adoption native triviale :

1. **Compatibilité zéro-code** : le plugin fonctionne sans aucun changement de
   Vibe ; l'installation est une copie de répertoire.
2. **Contenu extractible** : `rules/` + `references/` forment un socle NR
   autonome (JSON documenté), réutilisable pour une intégration native
   (skill proposé à l'onboarding, base d'un mode audit produit) ou pour un
   référentiel commun multi-assistants.
3. **Droits clairs** : Apache-2.0 (code) + CC BY 4.0 (contenu), paternité INR.
4. **Aucun service externe** : pas de télémétrie, aucune dépendance pip/npm ; l'audit
   ne fait aucun appel réseau. Le hook de mise à jour lance `git fetch` sur le
   dépôt source au plus une fois par jour. Les deux hooks ont un timeout et un
   fail-open explicites.
5. **Canaux proposés** (cf. proposition INR niveau 1->3) : page de doc Vibe
   référençant le plugin ; registre de plugins ; à terme skill NR proposé par
   défaut et pratiques d'usage de l'agent co-écrites.

Ce dossier tient lieu de dossier d'intégration pour un éventuel travail
conjoint avec l'équipe produit Vibe.

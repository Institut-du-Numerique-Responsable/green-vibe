# Changelog

[English](CHANGELOG.md) · **Français**

Ce fichier consigne les évolutions de chaque version (SemVer). Traduction
française de [CHANGELOG.md](CHANGELOG.md).

## 1.0.0 (2026-12-28)

- Registre de décisions et liste d'exclusion branchés dans le CLI : `audit`
  et `score` lisent `.green-vibe/decisions.md` (ACCEPTED masque un constat
  pour ce fichier, TODO reste visible) et `.green-vibe/ignore` (motifs de
  chemins exclus du scan, appliqués après expansion des répertoires).
  Surcharge par `--decisions` / `--ignore` ou `GREEN_VIBE_DECISIONS` /
  `GREEN_VIBE_IGNORE`. Le JSON d'audit indique `hidden_by_decisions` et le
  chemin du registre quand des constats ont été masqués.
- Commande `score` : densité de constats pondérée pour 1000 lignes de code
  (high=3, medium=2, low=1), avec `--json` pour l'historisation. Un score
  compte des motifs connus, pas des joules.
- Mode économe `GREEN_VIBE_LEAN` (séparé par virgules, insensible à la casse)
  : `report` remplace le bilan complet par un résumé en une ligne, `audit`
  silience la sortie du hook post-edit, `all` ou `1` désactive tout. La
  détection et les constats restent actifs dans tous les cas.
- Installeur sobre : `rsync --delete --delete-excluded` remplace la copie
  complète, la copie installée ne porte que ce que le plugin charge et
  supprime les fichiers retirés en amont. Les artefacts de développement
  (`.git`, `tests/`, `evals/`, caches, `.remember`) sont exclus, et la
  vérification post-installation tourne avec `python3 -B` : aucun bytecode
  ne finit dans la copie installée.
- `install.sh update` : récupère les changements du dépôt source
  (fast-forward uniquement) et resynchronise la copie installée, en
  affichant le changement de version.
- Mises à jour automatiques : un hook `post_agent` fail-open
  (`green-vibe-auto-update`) vérifie le dépôt source au plus une fois par
  jour (tampon), ne pull que sur un arbre propre, resynchronise la copie
  installée puis demande un `/reload-plugins`. Suspension :
  `touch ~/.vibe/.green-vibe/no-autoupdate`. Portée utilisateur uniquement.
- `install.sh uninstall [project]` remplace le `rm -rf` manuel ; la portée
  projet se résout à la racine git de l'appelant.

- 30 règles NR-TOK de sobriété des tokens (`rules/tokens.json`) : réponses,
  contexte, opérations, choix du modèle, qualité et mesure. Chaque fiche
  porte le niveau INR (7 obligatoires, 5 conditionnelles, 18 recommandées) et
  des liens `see` vers les pratiques d'usage qu'elle recoupe. Jamais
  sélectionnées automatiquement ; `rules tokens` les affiche, avec le niveau
  à côté de la priorité.
- Le bilan gagne un bloc « Sobriété des tokens » (NR-TOK-030) après toute
  tâche qui lance des outils ou modifie des fichiers. Il n'invente aucune
  métrique.
- `SKILL.md` : règles d'écriture des réponses (pas de tiret quadratin, pas
  d'idée ni de liste annoncée, pas de pseudo-clivée, d'épanorthose,
  d'anaphore ni d'antithèse binaire). Le rendu du bilan perd ses tirets
  quadratins.
- Doublons fusionnés : NR-USAGE-005 (bon modèle), 006 (outils
  déterministes), 019 (panels d'agents) et 023 (réponses denses) répétaient
  NR-TOK-023, 025, 024 et 001. NR-TOK reprend leurs nuances (exigence de
  qualité laissée à l'utilisateur, démarrage à froid de chaque agent,
  `[utility_models]`, format demandé) et les liens `see` pointent vers
  NR-TOK. 25 pratiques d'usage.
- NR-DATA-007 détecte en PHP une valeur concaténée après un opérateur SQL et
  ignore un nom de table ou un préfixe concaténé (`$wpdb->prefix`), le faux
  positif corrigé dans green-claude #56. Des tests de non-régression
  couvrent ce cas et un `return` multi-lignes.
- Guide en français et en anglais : sept nouvelles pages par langue dans
  `docs/` (accueil, lire un audit, recettes, référentiels, sobriété des tokens,
  questions fréquentes, écrire une règle). `scripts/publish-wiki.py` recopie
  `docs/` dans le wiki GitHub.
- Documentation corrigée : les détecteurs spéciaux rendent `REVIEW`, et la page
  Architecture décrit le hook de mise à jour et son `git fetch`. Supprimer
  `hooks.toml` coupe aussi la mise à jour automatique.
- 312 règles. Tests : 89.

## 0.2.2 (2026-10-17)

- NR-USAGE-028 nomme l'agent intégré `ask`, comme le CLI de Vibe
  (`vibe --help`, `BuiltinAgentName`) ; la doc de Vibe l'appelle `default`.
  Signalé en amont dans mistralai/mistral-vibe#1279.

## 0.2.1 (2026-10-17)

Corrections issues de la revue de code de la 0.2.0 ; aucune règle ajoutée
ni retirée.

- Les commentaires de bloc Julia (`#= =#`) et Nim (`#[ ]#`) sont masqués, et
  une transposée Julia (`A'`) n'ouvre plus de chaîne.
- `select` détecte Solid dans les fichiers `.js`/`.ts` simples et Angular à
  partir des seuls templates `*.component.html`.
- 30 motifs bornés (`[^}]{0,2000}`, `[^>]{0,1000}`) : le temps d'audit reste
  linéaire sur un fichier où il manque une accolade ou un chevron fermant.
- Les gardes de fichier ne s'évaluent qu'après le premier constat d'un
  motif ; leur sensibilité à la casse est documentée.
- Tests : 61 (commentaires de bloc, transposée, détection Solid/Angular,
  accolades non fermées).

## 0.2.0 (2026-10-17)

Catalogue étendu et cadrage Numérique Responsable élargi
(Green IT, IT for Green, IT for Social, Social for IT).

- 286 règles (+137) : 128 transversales, 129 langages/frameworks, 29 usages.
- 19 nouveaux catalogues : Go, Rust, PHP, Ruby, C#, Kotlin, Swift, C, C++,
  Scala, Julia, Nim, Zig, React, Vue, Angular, Svelte, Solid, Astro.
- Langages existants complétés (Python, JS/TS, Java, SQL, shell, HTML/CSS).
- Accessibilité et inclusion : sous-titres (NR-UX-009), zoom (NR-UX-010),
  focus visible (NR-UX-011), langage clair (NR-UX-012), langue du document
  (NR-LANG-HTML-004), tâche essentielle accessible à tous (NR-SERVICE-010),
  impact des choix montré aux usagers (NR-UX-008).
- Transversal : IA (baseline déterministe, mesure, quantisation, streaming,
  données filtrées), réseau, NoSQL, systèmes distribués, mobile, IoT,
  gouvernance (responsable nommé, preuves datées sans auto-certification).
- Usage de Vibe : 13 pratiques ajoutées et les 16 existantes vérifiées sur
  Vibe 2.26 et sa documentation (`/compact`, `/branch`, `/rewind`, sous-agent
  `explore`, `vibe --prompt` borné, moindre privilège, AGENTS.md, skills,
  contenus inclusifs). NR-USAGE-007/013 ne promettent plus de file d'entrée.
- Moteur : gardes de fichier `exclude_file`, `exclude_import` et
  `require_file`, options de motif `in_loop` et `text`, masquage Rust
  (lifetimes), PHP/Ruby, Julia/Nim ; sélection des frameworks par détection
  (nom de fichier, import) ; motifs compilés une seule fois.
- Revue : cinq motifs `^\s*` rendus linéaires (`^[ \t]*`) ; `exclude_file`
  lit le texte masqué, `exclude_import` gère les imports ; gardes trop larges
  retirées (NR-LANG-RS-005 `#[cfg(test)]`, NR-LANG-GO-001/002) ; masquage
  PHP/Ruby en une passe (`'#'` dans une chaîne) ; `async for` reconnu.
- Faux positif corrigé : NR-ALGO-009 ne prend plus `function List(props)`
  pour `list(x)` en JS.
- Provenance : chaque fiche porte `INR` et ses référentiels (RGESN, RGAA,
  WCAG) ; matrice de correspondance et `scripts/matrix.py` retirés.
- Documentation : en anglais, avec une traduction française (`docs/fr/`,
  `README.fr.md`, `evals/README.fr.md`, `CHANGELOG.fr.md`) ; dépannage,
  options CLI, flux de données, wording NR (plus que le Green IT).

## 0.1.0 (2026-10-17)

Première version : règles Numérique Responsable natives pour Mistral Vibe.

- 149 règles NR-*, fiches LLM-natives (`what/why/how/verify/limits`,
  provenance, référence RGESN) : 13 familles transversales, 6 langages,
  16 pratiques d'usage responsable de Vibe.
- Moteur de sélection déterministe par contexte (index compact + familles).
- Moteur d'audit statique : 73 règles avec détection (regex avec scoping,
  détecteurs spéciaux), masquage chaînes/commentaires, statuts
  FAIL/REVIEW avec notes de limites.
- Rapport normalisé à 5 statuts ; `verified` uniquement avec preuve d'un
  contrôle exécuté ; bilan pédagogique (modes discret / pédagogique / audit).
- Hook Vibe `post_tool` fail-open auditant le contenu ajouté par chaque
  écriture.
- Plugin Agent Plugins 1.0 (skill, hooks, knowledge), installateur, 40 tests
  unitaires et d'intégration.
- Documentation : installation, utilisation, architecture (socle commun /
  adaptateur), règles, validateurs, maintenance.

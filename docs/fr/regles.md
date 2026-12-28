# Le catalogue de règles d'écoconception de Green Vibe

[English](../rules.md) · **Français**

Le catalogue de Green Vibe réunit 312 règles de Numérique Responsable, écrites en JSON et rangées par famille, langage ou usage. Cette page de référence décrit ce qu'il contient, les champs d'une fiche, les principes qui encadrent son évolution et les détails à connaître pour ajouter une règle de langage.

## Contenu

- **13 familles transversales** (`rules/core/`) : strategy, service, architecture, ux, content, frontend, backend, data, api, infra, algo, ai et measure. Elles couvrent les 9 familles du RGESN 2024.
- **25 catalogues de langages et de frameworks** (`rules/lang/`) :
  - langages : python, javascript (JS/TS), java, sql, html-css, shell, go, rust, php, ruby, csharp, kotlin, swift, c, cpp, scala, julia, nim et zig ;
  - frameworks : react, vue, angular, svelte, solid et astro. Ils partagent les extensions JS/TS, donc `select` les reconnaît au nom de fichier ou aux imports, l'extension ne suffisant pas.
- **25 pratiques d'usage** (`rules/usage.json`), pour se servir de Vibe de façon sobre, fiable et éthique : brief, contexte, `/compact`, `/branch`, `/rewind`, choix du modèle, sous-agents, exécutions headless bornées, moindre privilège, AGENTS.md, skills et contenus inclusifs.
- **30 règles de sobriété des tokens** (`rules/tokens.json`, NR-TOK-001 à 030) : réponses, contexte, opérations, choix du modèle, qualité et mesure.

Les deux derniers ensembles portent sur la conversation et ne sont jamais sélectionnés automatiquement. Affichez-les avec `rules usage` et `rules tokens`.

## Schéma d'une fiche

| Champ | Contenu |
|---|---|
| `id`, `title` | Identifiant stable NR-* et intitulé |
| `what` | La règle, impérative, une phrase |
| `why` | La raison (matière pédagogique du bilan) |
| `how` | Application concrète |
| `detect` | `automation` : `full` / `partial` / `special` / `none` + `patterns` (regex + `scope`, gardes optionnelles `exclude_file` / `exclude_import` / `require_file`, options `in_loop` et `text`) ou `detector` |
| `verify` | `method` (static/test/measure/review) + `how` : le contrôle propre à la règle |
| `limits` | Limites connues, affichées avec les résultats |
| `priority` | high / medium / low |
| `level` | NR-TOK seulement : mandatory / recommended / conditional (priorité INR) |
| `applies` | Périmètres d'application |
| `origin` | Provenance : `INR`, puis les référentiels liés (`RGESN 7.1`, `RGAA 4.1 criterion 10.7`, `WCAG 2.2 SC 2.4.7`…) |
| `rgesn` | Critère RGESN associé quand il s'applique (sinon null) |
| `see` | Règles liées / références |

Les identifiants NR-* appartiennent à Green Vibe et ne correspondent pas à des numéros de critères officiels. Pour ceux-ci, regardez `rgesn` et `origin`.

## Gouvernance

**Provenance.** Chaque fiche porte `INR` et les référentiels qu'elle applique (RGESN, RGAA, WCAG…). Elle ne cite un référentiel que si elle en applique vraiment le critère.

**Validation.** L'INR valide les fiches. Une contribution externe commence à l'état de brouillon et rejoint le catalogue après relecture et validation.

**Versions.** Chaque catalogue a sa version, en tête de fichier, et le plugin a la sienne (`VERSION`, `plugin.json`). Selon SemVer, corriger une fiche incrémente le patch, ajouter une règle le numéro mineur, changer le schéma le numéro majeur. Les évolutions sont consignées dans `CHANGELOG.md`.

**Contradictions.** Quand deux règles divergent, nous ne les fusionnons pas en silence : la fiche prend position et signale la divergence dans `limits`.

**Dépréciation.** Une règle abandonnée reste dans le catalogue avec `status: deprecated` (une fois ce champ introduit) ou en sort avec une entrée au `CHANGELOG`. Son identifiant n'est jamais réutilisé.

## Ajouter une règle (périmètre langages)

La page [Écrire une règle](ecrire-une-regle.md) montre un exemple complet. Voici les points techniques qu'elle n'aborde pas.

1. Écrivez la fiche dans `rules/lang/<langage>.json`, avec tous les champs. Un nouveau langage demande aussi son extension dans `EXT_SCOPES`, son masquage dans `audit.mask_text` et sa famille dans `context._lang_family_scopes` (ou `FRAMEWORK_FAMILIES` pour un framework).
2. Si la règle est automatisable, ajoutez le motif avec un `scope` et une `note` qui décrit précisément ses limites. Le catalogue accepte des faux positifs, à condition de les annoncer.
3. Régénérez `rules/index.json` avec `python3 validators/green-vibe index`.
4. Ajoutez un test sur une fixture conforme et une fixture non conforme (`tests/unit/test_lang_catalogs.py`, fixtures dans `tests/fixtures/lang/`).
5. Lancez la suite de tests, puis mettez à jour `CHANGELOG.md` et `CHANGELOG.fr.md`.

### Les gardes de fichier

Trois gardes facultatives réduisent le bruit. Chacune est une liste d'expressions régulières.

| Garde | Texte lu | Effet |
|---|---|---|
| `exclude_file` | Masqué | Le motif se tait si le code traite déjà le sujet (`defer resp.Body.Close()`, `takeUntilDestroyed`…). Un appel cité en commentaire ne compte pas |
| `exclude_import` | Brut | Un import écarte le motif (autre framework, bibliothèque de virtualisation) |
| `require_file` | Brut | Le motif ne s'applique que si le fichier contient l'une des expressions (import `@angular/core`, `solid-js`…) |

Une garde agit sur tout le fichier. Trop large, elle fait taire de vrais candidats. Contrairement aux motifs, les gardes sont sensibles à la casse, et le moteur ne les évalue qu'après un premier constat.

### Les options d'un motif

Un motif lit normalement le texte masqué ; avec `"text": "raw"`, il lit aussi les littéraux. Avec `"in_loop": true`, il ne garde un constat que dans le corps d'une boucle for ou while, repéré par l'indentation.

Pour l'indentation en début de ligne, écrivez `^[ \t]*` et jamais `^\s*` : `\s` avale aussi les retours à la ligne, ce qui rend l'analyse quadratique. Un test le vérifie.

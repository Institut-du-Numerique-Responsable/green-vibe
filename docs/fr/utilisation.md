# Utiliser Green Vibe : de la demande au bilan

[English](../usage.md) · **Français**

À chaque intervention, Green Vibe analyse les fichiers concernés, choisit les règles utiles, puis Mistral Vibe les applique en écrivant le code. Un audit vérifie ensuite le résultat, et un bilan vous dit ce qui a été fait, contrôlé ou laissé de côté. Vous n'avez rien à lancer vous-même : l'agent s'en charge.

```text
Demande -> Analyse du contexte -> Sélection des règles -> Application
        -> Vérification -> Résultats normalisés -> Bilan pédagogique
```

Les commandes ci-dessous sont celles que l'agent utilise. Elles sont utiles à connaître si vous voulez vérifier son travail ou les lancer sans lui.

## 1. Sélection des règles

Charger 312 règles pour modifier une requête SQL n'aurait pas de sens. La commande `select` regarde donc les fichiers de la tâche et ne garde que ce qui les concerne :

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" select src/ --family ai
```

Elle renvoie du JSON : les langages détectés, les marqueurs du projet, les familles retenues et les identifiants des règles.

Certaines familles accompagnent toutes les sélections, parce qu'elles valent pour n'importe quel code : stratégie, service, architecture, mesure et algorithmie. Les familles frontend, backend, data, api et infra ne s'ajoutent que si le contexte le justifie. Les 25 règles `NR-USAGE-*`, sur l'usage de Vibe, et les 30 règles `NR-TOK-*`, sur la sobriété des tokens, ne sont jamais sélectionnées automatiquement : elles concernent la conversation et non les fichiers.

Pour lire une règle ou toute une famille :

```bash
python3 "$GV/validators/green-vibe" rules NR-DATA-004
python3 "$GV/validators/green-vibe" rules usage
python3 "$GV/validators/green-vibe" rules tokens
```

Chaque fiche énonce la règle (`what`), sa raison (`why`), la façon de l'appliquer (`how`) et de la vérifier (`verify`). Elle précise aussi ses limites (`limits`), sa priorité (`priority`), son périmètre (`applies`), sa provenance (`origin`, l'INR et les référentiels) et, quand il existe, le critère RGESN associé (`rgesn`).

## 2. Application

Le modèle applique les règles sélectionnées pendant qu'il écrit, avec trois garde-fous :

- une règle ne passe jamais avant la sécurité, l'exactitude, la résilience ou l'accessibilité ;
- il n'optimise pas sans avoir profilé (NR-ALGO-001) ;
- si une règle contredit une décision que vous avez prise, il expose l'arbitrage en une phrase, puis livre ce que vous avez décidé.

## 3. Vérification

L'audit porte sur les fichiers modifiés :

```bash
python3 "$GV/validators/green-vibe" audit src/ > /tmp/gv-audit.json
```

Chaque constat indique la règle, le fichier et la ligne, une note sur les limites du détecteur et la façon de corriger (`how`). Il porte aussi un statut : `FAIL` quand un détecteur déterministe a reconnu le défaut avec une confiance élevée, `REVIEW` quand il faut lire le contexte pour trancher.

Toutes les règles ne se vérifient pas ainsi. Celles qui portent sur une façon de faire (`automation: none`) demandent un test, une mesure ou une revue, que leur champ `verify` nomme. Tant que ce contrôle n'a pas été exécuté, leur statut reste `not_tested`. Il faut une exécution pour passer à `verified`.

### Registre de décisions et liste d'exclusion

Un projet a de bonnes raisons de s'écarter d'une règle. Pour que le même constat ne revienne pas à chaque audit, Green Vibe lit par défaut deux fichiers à la racine du projet.

`.green-vibe/decisions.md` contient vos arbitrages, un par ligne, sous la forme `NR-XXX  chemin/fichier  ACCEPTED|TODO  raison`. `ACCEPTED` masque la règle pour ce fichier seulement, et le JSON d'audit compte ces constats dans `hidden_by_decisions`. `TODO` les laisse visibles, car une dette assumée reste une dette.

`.green-vibe/ignore` contient des motifs `grep -E` de chemins à ne pas analyser, comme des suites de tests ou des catalogues de règles. Le filtrage s'applique après l'expansion des répertoires.

Pour utiliser d'autres emplacements, passez `--decisions <chemin>` et `--ignore <chemin>`, ou définissez les variables `GREEN_VIBE_DECISIONS` et `GREEN_VIBE_IGNORE`.

### Score

Le score donne une densité de constats pour tout un dossier :

```bash
python3 "$GV/validators/green-vibe" score src/              # lisible
python3 "$GV/validators/green-vibe" score src/ --json       # historisable
```

Chaque constat pèse selon sa priorité (high=3, medium=2, low=1), et le total est rapporté à 1000 lignes de code analysées. Ce chiffre compte des motifs connus, pas des joules. Il sert à comparer un projet à lui-même dans le temps ; viser zéro n'aurait pas de sens.

### Mode économe

Une fois les règles connues, vous pouvez alléger les sorties avec `GREEN_VIBE_LEAN`. Les valeurs se séparent par des virgules, sans distinction de casse. La détection reste active dans tous les cas.

| Valeur | Effet |
|---|---|
| `report` | Le bilan tient en une ligne |
| `audit` | Le hook qui suit chaque écriture n'affiche rien |
| `all` ou `1` | Les deux |

## 4. Bilan pédagogique

Le bilan rassemble les résultats de l'audit, les règles sélectionnées et les contrôles réellement effectués :

```bash
python3 "$GV/validators/green-vibe" report \
  --audit /tmp/gv-audit.json \
  --selected NR-DATA-001 NR-DATA-002 ... \
  --verified "NR-DATA-004=tests/test_pagination.py::test_last_page" \
  --intervention "Pagination par curseur sur /orders" \
  --mode pedagogique
```

Chaque règle y reçoit l'un de ces statuts :

| Statut | Sens |
|---|---|
| `verified` | Le contrôle propre à la règle a tourné et il passe |
| `failed` | La violation est confirmée |
| `manual_review_required` | Il reste un candidat à trancher selon le contexte |
| `not_tested` | La règle a été appliquée, mais aucun contrôle n'a été exécuté |
| `not_applicable` | La règle est hors du périmètre, et le bilan dit pourquoi |

Il ne cite que des règles sélectionnées, appliquées ou vérifiées pendant l'intervention, et n'annonce un gain environnemental qu'accompagné de sa mesure.

### Les trois modes

Le mode règle le niveau de détail. **Discret** convient aux petites modifications : les règles, leur statut et une notion à retenir. **Pédagogique**, le mode par défaut, ajoute les actions, leurs justifications, les vérifications et les enseignements. **Audit** montre tout : chaque règle évaluée, sa provenance, les références RGESN, les preuves, les limites et les arbitrages.

### Bloc sobriété des tokens

Quand une tâche a lancé des outils ou modifié des fichiers, l'agent termine le bilan par un bloc « Sobriété des tokens » (NR-TOK-030). Il y indique les règles NR-TOK appliquées, les optimisations, les tests exécutés, les limites et les mesures que Vibe fournit : tokens d'entrée, de sortie et de cache, nombre d'appels.

Si une mesure manque, il écrit « non disponible » au lieu d'inventer un chiffre, et il ne donne un pourcentage d'économie que face à une référence comparable. Une simple question n'entraîne pas de bloc.

## Exemple complet

Le scénario décrit dans [evals/README.fr.md](../../evals/README.fr.md) enchaîne la sélection, l'audit, le rapport et le bilan sur les fichiers de `tests/fixtures/`. Vous pouvez le rejouer chez vous.

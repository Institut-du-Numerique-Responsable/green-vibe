# Écrire une règle d'écoconception pour Green Vibe

[English](../write-a-rule.md) · **Français**

Pour ajouter une règle à Green Vibe, vous écrivez une fiche JSON, vous régénérez l'index, puis vous ajoutez un test qui prouve que le défaut est bien repéré. Cette page déroule ces étapes à partir d'une règle Python qui existe déjà ; tous les champs sont décrits dans la [base de règles](regles.md#schéma-dune-fiche).

Avant d'écrire quoi que ce soit, trouvez une référence vérifiable, comme un critère du RGESN ou des WCAG. Sans elle, la règle restera à l'état de brouillon.

## 1. Choisir le fichier

Une règle valable dans tous les langages va dans `rules/core/<famille>.json`. Si elle est propre à un langage ou à un framework, placez-la dans `rules/lang/<langage>.json`.

## 2. Écrire la fiche

Les fiches sont rédigées en anglais. Voici `NR-LANG-PY-009`, qui demande de réutiliser une session HTTP :

```json
{
 "id": "NR-LANG-PY-009",
 "title": "Reuse HTTP sessions, stream large bodies",
 "what": "Make repeated HTTP calls through one requests.Session/httpx.Client with timeouts; stream large uploads and downloads instead of reading them whole.",
 "why": "Module-level requests.get opens a new connection each time: DNS and TLS handshake repeated per call. An unbounded .content or read() loads the whole payload into memory.",
 "how": "with requests.Session() as s: s.get(url, timeout=(3, 10)); stream=True + iter_content(chunk_size=...) for large bodies.",
 "detect": {
  "automation": "partial",
  "patterns": [
   {
    "re": "\\brequests\\.(get|post|put|patch|delete)\\(",
    "scope": ["py"],
    "note": "Module-level requests call inside a loop: no connection reuse.",
    "exclude_file": ["requests\\.Session\\(", "httpx\\.(Async)?Client\\("],
    "in_loop": true
   }
  ]
 },
 "verify": {
  "method": "review",
  "how": "Repeated calls go through a shared session; large bodies are streamed."
 },
 "limits": [],
 "priority": "medium",
 "applies": ["py", "backend"],
 "origin": ["INR", "RGESN 7.2"],
 "rgesn": "7.2",
 "see": ["NR-BACK-001", "NR-BACK-009"]
}
```

La partie `detect` mérite qu'on s'y arrête, car c'est elle qui décide de la qualité des constats. Avec `automation: partial`, ils sortent en `REVIEW`. La valeur `full` les ferait sortir en `FAIL` : réservez-la à un motif qui ne laisse aucune ambiguïté.

Un appel isolé à `requests.get` n'a rien de grave. L'option `in_loop` ne garde donc que les appels placés dans une boucle, et `exclude_file` fait taire la règle si le fichier utilise déjà une session. Reste la `note`, que le lecteur verra à côté du constat : servez-vous-en pour dire ce que le motif ne peut pas savoir.

## 3. Régénérer l'index

```bash
python3 validators/green-vibe index
```

## 4. Essayer et tester

Essayez d'abord la règle à la main, sur un fichier fautif et sur un fichier correct :

```bash
python3 validators/green-vibe audit exemple.py
```

Ajoutez ensuite un fichier fautif dans `tests/fixtures/lang/` et la règle attendue dans `EXPECTED`, en tête de `tests/unit/test_lang_catalogs.py`. Écrivez aussi un cas correct, qui ne doit rien déclencher. Puis lancez toute la suite :

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

Un test échouera probablement sur le nombre de règles, que ce guide mentionne : mettez-le à jour. Cherchez aussi l'ancien total dans les README, `plugin.json` et les autres pages, qu'aucun test ne couvre.

## 5. Finir la contribution

Ajoutez une ligne à `CHANGELOG.md` et à `CHANGELOG.fr.md`, puis relisez les exigences de [Maintenance et contribution](maintenance.md#contribution) avant d'ouvrir votre pull request.

# Écrire une règle d'écoconception pour Green Vibe

[English](../write-a-rule.md) · **Français**

Cette page suit une règle Python existante, du JSON au test. La page [Base de règles](regles.md#schéma-dune-fiche) décrit tous les champs.

## 1. Choisir le fichier

| Votre règle vaut pour | Fichier |
|---|---|
| Tous les langages | `rules/core/<famille>.json` |
| Un langage ou un framework | `rules/lang/<langage>.json` |

Trouvez d'abord une référence vérifiable. Sans elle, la règle reste à l'état de brouillon.

## 2. Écrire la fiche

Rédigez-la en anglais. Voici `NR-LANG-PY-009` :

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

| Choix | Effet |
|---|---|
| `automation: partial` | Le constat sort en `REVIEW`. `full` donne `FAIL` : réservez-le à un motif sans ambiguïté |
| `exclude_file` | La règle se tait si le fichier utilise déjà une session |
| `in_loop` | La règle garde les appels placés dans une boucle |
| `note` | Le lecteur la voit à côté du constat. Dites ce que le motif ne sait pas |

## 3. Régénérer l'index

```bash
python3 validators/green-vibe index
```

## 4. Essayer et tester

```bash
python3 validators/green-vibe audit exemple.py
```

Essayez un fichier fautif et un fichier correct. Ajoutez ensuite un fichier fautif dans `tests/fixtures/lang/` et la règle attendue dans `EXPECTED`, en tête de `tests/unit/test_lang_catalogs.py`. Écrivez aussi un cas correct, qui ne doit rien déclencher.

```bash
python3 -m unittest discover -s tests -t . -p "test_*.py"
```

Le nombre de règles figure dans ce guide. Un test échoue tant que vous ne l'avez pas mis à jour. Cherchez aussi l'ancien total dans les README, `plugin.json` et les autres pages, qu'aucun test ne couvre.

## 5. Finir la contribution

Ajoutez une ligne à `CHANGELOG.md` et à `CHANGELOG.fr.md`, puis suivez [Maintenance et contribution](maintenance.md#contribution).

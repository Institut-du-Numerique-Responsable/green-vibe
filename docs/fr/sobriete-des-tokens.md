# Réduire les tokens consommés par Mistral Vibe

[English](../token-sobriety.md) · **Français**

À chaque échange, Mistral Vibe traite des tokens : votre demande, les fichiers qu'il lit, la sortie des outils et sa propre réponse. En traiter moins, c'est faire moins de calcul. Green Vibe y consacre 30 règles, nommées NR-TOK, que l'agent suit de son côté, et 25 pratiques qui dépendent surtout de vous.

## Ce que vous pouvez faire

Le plus gros levier est le contexte. Tout ce que contient une session est relu à chaque échange, même quand cela ne sert plus. Tapez donc `/clear` quand vous changez de tâche. Au milieu d'un long travail, `/compact`, suivi de ce qu'il faut garder, résume les étapes terminées.

Quand Vibe part dans une mauvaise direction, le corriger message après message laisse toutes les fausses pistes dans la conversation. Revenez plutôt en arrière avec `/rewind` et reformulez. Si vous voulez tenter une idée incertaine, `/branch` garde la session principale propre.

La façon de demander compte aussi. Si vous savez quel fichier est concerné, nommez-le : l'agent n'aura pas à le chercher. Et si vous répétez la même consigne d'une session à l'autre, écrivez-la dans `AGENTS.md`.

## Les règles que l'agent suit

| Famille | Règles | Exemple |
|---|---|---|
| Réponses | NR-TOK-001 à 006 | Répondre d'abord |
| Contexte | NR-TOK-007 à 014 | Chercher avant de lire |
| Opérations | NR-TOK-015 à 022 | Trouver la cause avant de modifier |
| Modèles | NR-TOK-023 à 026 | Choisir un modèle à la taille de la tâche |
| Qualité et mesure | NR-TOK-027 à 030 | La qualité passe avant l'économie |

Sept d'entre elles s'appliquent en permanence : NR-TOK-007, 011, 015, 016, 022, 027 et 030. Vous pouvez lire les règles de tokens et les pratiques d'usage dans le terminal :

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules tokens
python3 "$GV/validators/green-vibe" rules usage
```

## Suivre ce qui a été consommé

Après une tâche qui lance des outils ou modifie des fichiers, l'agent ajoute au bilan un bloc « Sobriété des tokens ». Vibe ne fournit pas toujours les mesures ; dans ce cas, le bloc indique « non disponible ».

## Tokens et carbone

Green Vibe ne convertit pas les tokens en grammes de CO₂. Consommer moins de tokens est un gain technique, et personne ne peut en déduire un effet sur l'environnement sans l'avoir mesuré.

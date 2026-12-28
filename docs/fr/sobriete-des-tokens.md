# Réduire les tokens consommés par Mistral Vibe

[English](../token-sobriety.md) · **Français**

Vibe traite des tokens à chaque échange : votre demande, les fichiers lus, les sorties d'outils, sa réponse. Moins de tokens, c'est moins de calcul. Green Vibe porte 30 règles sur ce sujet, nommées NR-TOK, et 25 pratiques d'usage.

## Vos gestes

| Situation | Geste |
|---|---|
| Vous changez de tâche | Tapez `/clear` |
| Vous finissez une étape d'une longue tâche | Tapez `/compact` suivi de ce qu'il faut garder |
| Vibe part dans une mauvaise direction | Revenez en arrière avec `/rewind`, puis reformulez |
| Vous tentez une piste risquée | Tapez `/branch` pour garder la session principale propre |
| Vous répétez la même consigne | Écrivez-la dans `AGENTS.md` |
| Vous connaissez le fichier concerné | Nommez-le dans la demande |

## Les règles que l'agent suit

| Famille | Règles | Exemple |
|---|---|---|
| Réponses | NR-TOK-001 à 006 | Répondre d'abord |
| Contexte | NR-TOK-007 à 014 | Chercher avant de lire |
| Opérations | NR-TOK-015 à 022 | Trouver la cause avant de modifier |
| Modèles | NR-TOK-023 à 026 | Choisir un modèle à la taille de la tâche |
| Qualité et mesure | NR-TOK-027 à 030 | La qualité passe avant l'économie |

L'agent applique toujours sept d'entre elles : NR-TOK-007, 011, 015, 016, 022, 027 et 030.

```bash
GV="$HOME/.vibe/plugins/green-vibe"
python3 "$GV/validators/green-vibe" rules tokens
python3 "$GV/validators/green-vibe" rules usage
```

## Le bloc du bilan

Après une tâche qui lance des outils ou modifie des fichiers, l'agent ajoute un bloc « Sobriété des tokens » au bilan. Il y écrit « non disponible » quand Vibe ne fournit pas la mesure.

## Tokens et carbone

Green Vibe ne convertit pas les tokens en grammes de CO₂. Un gain de tokens reste un gain technique tant que personne n'a mesuré son effet sur l'environnement.

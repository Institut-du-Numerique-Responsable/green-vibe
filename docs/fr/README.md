# Guide de Green Vibe

[English](../README.md) · **Français**

Green Vibe aide [Mistral Vibe](https://docs.mistral.ai/vibe/code/overview) à écrire un code sobre, accessible, fiable et éthique. Il donne à l'agent des règles de Numérique Responsable, audite le code sur votre machine et explique ses choix dans un bilan.

## Essayer en trois étapes

1. Clonez le dépôt et lancez l'installeur. Il vous faut Mistral Vibe, `python3` 3.10 ou plus récent et `rsync`.

   ```bash
   git clone https://github.com/Institut-du-Numerique-Responsable/green-vibe.git
   cd green-vibe
   ./scripts/install.sh
   ```

2. Dans Vibe, tapez `/reload-plugins`, puis `/plugins` pour vérifier que `green-vibe` apparaît.
3. Tapez `/green-vibe` et décrivez votre tâche.

## Utiliser Green Vibe

| Vous voulez | Page |
|---|---|
| Installer, configurer, mettre à jour ou retirer le plugin | [Installation](installation.md) |
| Suivre une intervention, de la sélection des règles au bilan | [Utilisation](utilisation.md) |
| Comprendre un constat et choisir quoi corriger | [Lire un audit](lire-un-audit.md) |
| Copier une commande pour votre cas | [Recettes](recettes.md) |
| Connaître les référentiels cités : RGESN, GR491, RGAA, Opquast | [Référentiels](referentiels.md) |
| Réduire les tokens que Vibe consomme | [Sobriété des tokens](sobriete-des-tokens.md) |
| Résoudre un problème | [Questions fréquentes](questions-frequentes.md) |

## Contribuer au projet

| Vous voulez | Page |
|---|---|
| Lancer les tests et préparer une contribution | [Maintenance et contribution](maintenance.md) |
| Ajouter une règle, du JSON au test | [Écrire une règle](ecrire-une-regle.md) |
| Connaître le catalogue, ses champs et sa gouvernance | [Base de règles](regles.md) |
| Connaître les commandes et le moteur d'audit | [Validateurs](validateurs.md) |
| Comprendre l'organisation du dépôt | [Architecture](architecture.md) |

## Les règles

| Ensemble | Règles | Exemple |
|---|---|---|
| Familles transversales | 128 | Paginer par curseur une grande collection |
| Langages et frameworks | 129 | Réutiliser une session HTTP en Python |
| Usage de Vibe | 25 | Donner un brief complet dès le départ |
| Sobriété des tokens | 30 | Chercher avant de lire |

## Ce que Green Vibe ne fait pas

- Il ne certifie aucune conformité au RGESN, au RGAA ou au GR491.
- Il ne mesure ni énergie, ni eau, ni carbone.
- Il ne bloque pas votre travail : le hook d'audit informe l'agent et laisse passer l'écriture.

Le [README](../../README.fr.md) présente la démarche et le [journal des versions](../../CHANGELOG.fr.md) liste les changements.

# Guide de Green Vibe

[English](../README.md) · **Français**

Green Vibe est un plugin pour [Mistral Vibe](https://docs.mistral.ai/vibe/code/overview), l'agent de code de Mistral. Il lui fournit des règles de Numérique Responsable pour écrire un code sobre, accessible, fiable et éthique, vérifie ce code sur votre machine, puis explique dans un bilan ce qui a été appliqué et pourquoi.

L'idée est de traiter ces questions pendant que le code s'écrit. Une pagination oubliée ou un formulaire inutilisable au clavier coûtent peu à corriger dans l'heure, beaucoup plus une fois en production.

## Essayer en trois étapes

1. Clonez le dépôt et lancez l'installeur. Il vous faut Mistral Vibe, `python3` 3.10 ou plus récent et `rsync`.

   ```bash
   git clone https://github.com/Institut-du-Numerique-Responsable/green-vibe.git
   cd green-vibe
   ./scripts/install.sh
   ```

2. Dans Vibe, tapez `/reload-plugins`, puis `/plugins` pour vérifier que `green-vibe` apparaît.
3. Tapez `/green-vibe` et décrivez votre tâche.

## Au quotidien

La page [Installation](installation.md) détaille les deux façons d'installer le plugin, ses réglages et sa mise à jour. Pour voir ce qui se passe entre votre demande et le bilan, lisez [Utilisation](utilisation.md).

Quand l'audit signale quelque chose, [Lire un audit](lire-un-audit.md) vous aide à décider si c'est un vrai problème. Les commandes les plus utiles sont réunies dans les [recettes](recettes.md), et les blocages courants dans les [questions fréquentes](questions-frequentes.md).

Deux pages traitent de sujets plus ciblés : [les référentiels](referentiels.md) dont s'inspirent les règles (RGESN, GR491, RGAA, Opquast), et [la sobriété des tokens](sobriete-des-tokens.md), pour limiter ce que Vibe lui-même consomme.

## Ce que contiennent les règles

Le catalogue compte 128 règles générales, valables quel que soit le langage, comme paginer par curseur une grande collection. S'y ajoutent 129 règles propres à un langage ou à un framework : en Python, par exemple, réutiliser une session HTTP.

Les autres concernent votre façon de travailler avec l'agent. Vous y trouverez 25 pratiques d'usage de Vibe, comme donner un brief complet dès le départ, et 30 règles de sobriété des tokens, comme chercher avant de lire.

## Ce que Green Vibe ne fait pas

Green Vibe ne certifie aucune conformité au RGESN, au RGAA ou au GR491, et il ne mesure ni énergie, ni eau, ni carbone. Il ne bloque pas non plus votre travail : quand le hook d'audit repère un défaut, il en informe l'agent et laisse passer l'écriture.

## Contribuer

Pour corriger ou compléter le projet, commencez par [Maintenance et contribution](maintenance.md), qui présente les tests et les exigences. [Écrire une règle](ecrire-une-regle.md) suit un exemple complet, du JSON au test. Les trois autres pages servent de référence : le [catalogue de règles](regles.md), les [validateurs](validateurs.md) et l'[architecture](architecture.md) du dépôt.

Le [README](../../README.fr.md) présente la démarche d'ensemble, et le [journal des versions](../../CHANGELOG.fr.md) liste les changements.

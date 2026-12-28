# Questions fréquentes sur Green Vibe

[English](../faq.md) · **Français**

Pour un problème d'installation, voyez d'abord le [dépannage](installation.md#dépannage).

## Pourquoi Vibe n'applique-t-il pas les règles ?

Le modèle choisit de charger ou non le skill. Tapez `/green-vibe`. Le hook audite aussi chaque écriture de l'agent sans attendre ce choix, si vous avez installé le plugin.

## Pourquoi l'audit ne trouve-t-il rien, même sur un mauvais fichier ?

Vérifiez le chemin. L'audit renvoie `"count": 0` pour un fichier absent, sans message d'erreur. Il ignore aussi les types de fichiers hors catalogue.

## Que faire si l'audit signale du code correct ?

Un `REVIEW` est un candidat, pas un verdict. [Notez votre décision](recettes.md#noter-une-décision) pour que l'agent et l'audit ne l'affichent plus, puis [ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-vibe/issues) avec un exemple minimal.

## Pourquoi le hook revient-il après la suppression de `hooks.toml` ?

Une mise à jour resynchronise la copie installée et restaure ce fichier. Il déclare aussi le hook de mise à jour automatique : le supprimer coupe les deux. Supprimez-le de nouveau après chaque `install.sh update`.

## Pourquoi mes changements dans la copie installée ont-ils disparu ?

L'installeur aligne `~/.vibe/plugins/green-vibe` sur le dépôt source et retire le reste. Faites vos changements dans le dépôt source.

## Green Vibe envoie-t-il mon code quelque part ?

Non. L'audit tourne sur votre machine, avec la bibliothèque standard de Python. Le hook de mise à jour contacte le dépôt Git source au plus une fois par jour, sans envoyer votre code. Vibe transmet vos échanges au modèle, comme dans toute session.

## Mon projet est-il conforme au RGESN si l'audit ne trouve rien ?

Vous ne pouvez pas le conclure. L'audit cherche des motifs dans le code, et beaucoup de critères portent sur l'organisation, l'hébergement ou la conception.

## Puis-je utiliser Green Vibe pour des clients ?

Oui. Les licences Apache-2.0 (code) et CC BY 4.0 (règles et documentation) autorisent l'usage commercial. Si vous redistribuez le projet, conservez les mentions et l'attribution. Voir la [licence](../../LICENSE).

## Existe-t-il une version pour d'autres agents ?

Oui : [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) pour Claude Code et [Green Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex) pour OpenAI Codex.

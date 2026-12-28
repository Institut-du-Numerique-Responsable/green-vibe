# Questions fréquentes sur Green Vibe

[English](../faq.md) · **Français**

Les réponses aux questions les plus courantes sur Green Vibe : des règles qui semblent ignorées, un audit vide ou trop bavard, la confidentialité de votre code, la conformité au RGESN et l'usage commercial. Pour un problème d'installation dans Mistral Vibe, voyez plutôt le [dépannage](installation.md#dépannage).

## Pourquoi Vibe n'applique-t-il pas les règles ?

C'est le modèle qui choisit de charger ou non le skill, et il peut passer à côté. Tapez `/green-vibe` pour le lui demander explicitement. Si vous avez installé le plugin, le hook audite de toute façon ce que l'agent écrit, sans dépendre de ce choix.

## Pourquoi l'audit ne trouve-t-il rien, même sur un mauvais fichier ?

Le plus souvent, le chemin est faux : pour un fichier absent, l'audit renvoie `"count": 0` sans message d'erreur. Il ignore aussi les types de fichiers que le catalogue ne couvre pas. Enfin, il ne cherche que des motifs connus, et un défaut peut lui échapper.

## Que faire si l'audit signale du code correct ?

[Notez votre décision](recettes.md#noter-une-décision) et le constat disparaîtra des réponses de l'agent comme de l'audit. C'est un cas prévu : un `REVIEW` vous demande votre avis, il ne condamne pas le code. Si la règle se trompe vraiment, [ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-vibe/issues) avec un exemple minimal, pour que nous puissions la corriger.

## Pourquoi le hook revient-il après la suppression de `hooks.toml` ?

Parce qu'une mise à jour resynchronise la copie installée et restaure ce fichier. Il faut le supprimer de nouveau après chaque `install.sh update`. Notez que `hooks.toml` déclare aussi la mise à jour automatique : en le supprimant, vous coupez les deux.

## Pourquoi mes changements dans la copie installée ont-ils disparu ?

L'installeur aligne `~/.vibe/plugins/green-vibe` sur le dépôt source et retire tout ce qui n'en vient pas. Faites vos changements dans le dépôt source, ils seront recopiés à la synchronisation suivante.

## Green Vibe envoie-t-il mon code quelque part ?

Non, l'audit tourne entièrement sur votre machine, avec la bibliothèque standard de Python. Le hook de mise à jour contacte bien le dépôt Git source, au plus une fois par jour, mais n'y envoie pas votre code. Vibe, de son côté, transmet vos échanges au modèle, comme dans toute session.

## Mon projet est-il conforme au RGESN si l'audit ne trouve rien ?

L'audit ne permet pas de le dire. Il cherche des motifs dans le code, alors que beaucoup de critères portent sur l'organisation, l'hébergement ou la conception du service.

## Puis-je utiliser Green Vibe pour des clients ?

Oui, l'usage commercial est autorisé. Le code est sous licence Apache-2.0, les règles et la documentation sous CC BY 4.0. Si vous redistribuez le projet, conservez les mentions et l'attribution. Le détail figure dans la [licence](../../LICENSE).

## Existe-t-il une version pour d'autres agents ?

Oui : [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) pour Claude Code et [Green Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex) pour OpenAI Codex.

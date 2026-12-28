# Installer et configurer Green Vibe dans Mistral Vibe

[English](../installation.md) · **Français**

Green Vibe s'installe comme un plugin de Mistral Vibe : vous clonez le dépôt et lancez `./scripts/install.sh`, soit pour tous vos projets, soit pour un seul. Il fonctionne ensuite sans réglage. Cette page explique aussi comment l'adapter, le mettre à jour et le retirer.

## Prérequis

Vous avez besoin de Mistral Vibe, de `python3 >= 3.10` et de `rsync`. Le plugin est au format Agent Plugins 1.0, que Vibe charge sans adaptation. Son code Python n'utilise que la bibliothèque standard, il n'y a donc aucune dépendance à installer. `rsync` sert à synchroniser la copie installée et à supprimer les fichiers périmés.

L'installeur vérifie la version de Python et la présence de `rsync` avant de commencer. Il ne copie que ce dont le plugin a besoin et laisse de côté les fichiers de développement (`.git`, `tests/`, `evals/`, caches).

## Installation

### Portée utilisateur (recommandée)

Sans argument, l'installeur place le plugin dans votre dossier personnel. Il est alors disponible dans tous vos projets et se met à jour seul.

```bash
./scripts/install.sh            # copie vers ~/.vibe/plugins/green-vibe
```

### Portée projet (dossier de confiance requis)

Cette option limite le plugin à un projet. Vibe ne le chargera que si vous avez marqué le dossier comme étant de confiance.

```bash
./scripts/install.sh project    # copie vers ./.vibe/plugins/green-vibe
```

### Vérifier dans Vibe

Tapez `/reload-plugins` ou redémarrez Vibe, puis `/plugins` : `green-vibe` doit apparaître avec ses composants (skill, hooks, knowledge).

Vous pouvez ensuite appeler le skill vous-même avec `/green-vibe`, ou laisser le modèle le charger quand une tâche touche à l'écoconception, à l'accessibilité, à la sobriété ou à une revue de code. La `description` du SKILL.md précise les cas prévus.

### Installation skill seule (sans plugin)

Il est possible d'utiliser le skill sans installer le plugin, mais vous perdez alors les hooks et le knowledge, que seul le plugin apporte. C'est pourquoi le plugin reste la voie recommandée.

Copiez `skills/green-vibe/` dans `~/.vibe/skills/` ou `.vibe/skills/`, et le reste du dépôt (`rules/`, `references/`, `validators/`) à côté. Le SKILL.md trouve les validateurs grâce à la variable `GV`, qui désigne la racine de Green Vibe et que vous devez définir dans la session :

```bash
export GV="$HOME/.vibe/skills/green-vibe-root"   # exemple : là où le dépôt a été copié
python3 "$GV/validators/green-vibe" stats
```

## Configuration

Rien n'est obligatoire ici. Ces options servent à réduire le bruit ou à changer le comportement par défaut.

| Option | Effet |
|---|---|
| Désactiver le hook d'audit | Supprimez `ai.mistral.vibe/hooks.toml` de la copie installée. Cela coupe aussi la mise à jour automatique, et `install.sh update` restaure le fichier. Le hook est fail-open : même actif, il ne bloque jamais |
| Accepter un constat | Ajoutez `.green-vibe/decisions.md` à la racine du projet audité (`NR-XXX  fichier  ACCEPTED/TODO  raison`). `ACCEPTED` masque le constat pour cette règle et ce fichier, dans les réponses du modèle comme dans l'audit en ligne de commande, qui indique combien de constats il a masqués. `TODO` le laisse visible |
| Exclure des chemins | Listez dans `.green-vibe/ignore` les motifs de chemins à ne pas analyser |
| Forcer des familles de règles | `select --family ai --family infra`, pour une tâche que la détection de contexte ne devine pas |
| Suspendre la mise à jour automatique | `touch ~/.vibe/.green-vibe/no-autoupdate`. Le hook de vérification sort aussitôt, le hook d'audit continue |
| Mode économe | Définissez `GREEN_VIBE_LEAN=report,audit` (ou `all`) : `report` réduit le bilan à une ligne, `audit` fait taire le hook. La détection reste active |

## Vérification de l'installation

Pour contrôler que les fichiers sont bien en place, lancez la commande `stats` depuis la copie installée :

```bash
python3 ~/.vibe/plugins/green-vibe/validators/green-vibe stats
# doit afficher 312 règles et les familles
```

Dans Vibe, `/plugins` doit lister `green-vibe` et `/green-vibe` doit charger le skill.

## Mise à jour

Le mode `update` récupère les changements du dépôt source, en fast-forward uniquement, puis resynchronise la copie installée :

```bash
git -C <dépôt green-vibe> pull        # optionnel : le mode update fait le pull lui-même
./scripts/install.sh update            # resynchronise la copie utilisateur
# puis dans Vibe : /reload-plugins
```

Il vous dit toujours ce qu'il a fait. Il affiche le changement de version (`0.2.2 -> 0.2.3`) ou, si votre dépôt source contient des modifications non committées, les synchronise telles quelles avec un avertissement.

Une session déjà ouverte garde la version du plugin chargée à son démarrage. Tapez `/reload-plugins` pour passer à la nouvelle.

## Mises à jour automatiques

En portée utilisateur, le plugin se met à jour seul. L'installeur a noté l'emplacement du dépôt source dans `~/.vibe/.green-vibe/`, et un hook y vérifie au plus une fois par jour, à la fin d'un tour, si des changements sont arrivés. Un fichier tampon limite cette vérification : les autres tours ne coûtent qu'un `stat`.

S'il y a du nouveau, le hook récupère les changements, resynchronise la copie installée et vous demande de taper `/reload-plugins`. D'ici là, la session garde sa version. Il ne procède qu'en fast-forward et seulement si le dépôt source est propre, donc il ne touche jamais à un travail non committé. En cas d'erreur, il s'arrête sans rien bloquer.

| Contrôle | Commande |
|---|---|
| Suspendre la mise à jour automatique | `touch ~/.vibe/.green-vibe/no-autoupdate` |
| Reprendre | `rm ~/.vibe/.green-vibe/no-autoupdate` |
| Mettre à jour immédiatement | `./scripts/install.sh update` |

Une copie en portée projet ne se met jamais à jour d'elle-même : c'est au projet de décider quand elle change.

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| `install.sh` refuse de continuer | `python3` est absent ou antérieur à 3.10, ou `rsync` manque dans le PATH | Installez Python 3.10+ et rsync, puis vérifiez `python3 --version` et `rsync --version` |
| `green-vibe` n'apparaît pas dans `/plugins` | La session était ouverte avant l'installation | Tapez `/reload-plugins` ou redémarrez Vibe |
| L'installation en portée projet est ignorée | Vibe ne considère pas le dossier comme étant de confiance | Marquez le dossier de confiance, puis `/reload-plugins` |
| Le hook ne dit rien après une écriture | C'est normal s'il n'y a rien à signaler. Sinon, il a rencontré une erreur et l'a passée sous silence (fail-open) | Lancez l'audit à la main : `python3 <racine>/validators/green-vibe audit <fichier>` |
| `select` ne retient aucune règle | Aucun langage n'est reconnu dans les chemins fournis | Forcez une famille : `select <chemins> --family <famille>` |

## Désinstallation

```bash
./scripts/install.sh uninstall             # portée utilisateur
./scripts/install.sh uninstall project    # portée projet
# puis /reload-plugins
```

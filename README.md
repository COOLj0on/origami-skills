# Home Assistant Origami Dashboard Skill

Un skill GitHub Copilot pour créer, modifier et dépanner des tableaux de bord Home Assistant construits avec [Bubble Card](https://github.com/Clooos/Bubble-Card) et [Origami](https://github.com/hazymorning/origami).

## Contenu

- `.github/skills/home-assistant-origami-dashboard/SKILL.md` — méthode, règles de conception et garde-fous.
- `.github/skills/home-assistant-origami-dashboard/references/patterns.md` — modèles YAML et liens vers les exemples du tableau de bord Origami.
- `.github/skills/home-assistant-origami-dashboard/references/test-cases.md` — scénarios manuels pour vérifier les réponses du skill.

Le skill privilégie les fonctions natives de Bubble Card, puis les modules Origami, les templates intégrés, les helpers/scripts Home Assistant et, en dernier recours, une carte personnalisée. Il ne doit pas inventer d’identifiants d’entités ni d’options.

## Installation

Pour l’utiliser dans un dépôt, copiez le dossier `.github/skills/home-assistant-origami-dashboard/` dans le même emplacement du dépôt cible. Pour une installation personnelle, placez-le dans `~/.copilot/skills/home-assistant-origami-dashboard/` (sous Windows : `%USERPROFILE%\.copilot\skills\home-assistant-origami-dashboard\`).

Une fois installé, demandez à Copilot de créer ou modifier une vue, une carte ou un pop-up Home Assistant avec Bubble Card et Origami. Fournissez le YAML existant et les identifiants réels des entités concernés. Un MCP Home Assistant peut aider à découvrir les entités si disponible, mais il est facultatif ; le skill privilégie la lecture seule et n’autorise pas de modification en direct sans accord explicite.

## Références principales

- [Origami : installation et conventions du tableau de bord](https://github.com/hazymorning/origami/blob/main/README.md)
- [Référence des modules Origami](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md)
- [Exemples de tableaux de bord Origami](https://github.com/hazymorning/origami/tree/main/dashboard)
- [Documentation Bubble Card](https://github.com/Clooos/Bubble-Card/blob/main/README.md)

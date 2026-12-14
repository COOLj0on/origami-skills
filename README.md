# Home Assistant Origami Dashboard Skill

Un skill GitHub Copilot pour créer, modifier et dépanner des tableaux de bord Home Assistant construits avec [Bubble Card](https://github.com/Clooos/Bubble-Card) et [Origami](https://github.com/hazymorning/origami).

## Contenu

- `.github/agents/home-assistant-dashboard.agent.md` — agent spécialisé pour appliquer la méthode du skill et encadrer l’usage facultatif du MCP.
- `.github/skills/home-assistant-origami-dashboard/SKILL.md` — méthode, règles de conception et garde-fous.
- `.github/skills/home-assistant-origami-dashboard/references/patterns.md` — modèles YAML et liens vers les exemples du tableau de bord Origami.
- `.github/skills/home-assistant-origami-dashboard/references/module-matrix.md` — compatibilité, rôle et prérequis des 11 modules Origami.
- `.github/skills/home-assistant-origami-dashboard/examples/` — dashboards complets d'exemple et manifeste des entités/modules/prérequis.
- `.github/skills/home-assistant-origami-dashboard/references/compatibility.md` — matrice des versions documentées et limites des vérifications effectuées.
- `.github/skills/home-assistant-origami-dashboard/references/troubleshooting.md` — diagnostic par symptôme et prochaines vérifications sûres.
- `.github/skills/home-assistant-origami-dashboard/references/request-brief.md` — brief facultatif à copier et format de restitution attendu.
- `.github/skills/home-assistant-origami-dashboard/references/accessibility-mobile.md` — repères d’accessibilité et d’usage mobile, sans prétendre valider le rendu.
- `.github/skills/home-assistant-origami-dashboard/references/acceptance-review.md` — résultats des vérifications effectuées et limites des contrôles runtime.
- `.github/skills/home-assistant-origami-dashboard/references/test-cases.md` — scénarios manuels d’acceptation.
- `.github/skills/home-assistant-origami-dashboard/references/agent-runtime-check.md` — vérification manuelle de l’agent dans le harness Copilot réel.
- `.github/skills/home-assistant-origami-dashboard/references/source-maintenance.md` — provenance et entretien des références.
- `.github/skills/home-assistant-origami-dashboard/scripts/validate_skill.py` — contrôle des métadonnées, liens locaux et exemples YAML.
- `.github/workflows/validate-skill.yml` — exécution automatique de ces contrôles sur push et pull request.

Le skill privilégie les fonctions natives de Bubble Card, puis les modules Origami, les templates intégrés, les helpers/scripts Home Assistant et, en dernier recours, une carte personnalisée. Il ne doit pas inventer d’identifiants d’entités ni d’options.

## Installation depuis GitHub

Ce dépôt publie un Agent Skill au format ouvert Agent Skills. GitHub Copilot et plusieurs autres agents peuvent l’installer depuis le dépôt avec GitHub CLI 2.90.0 ou ultérieur.

Prévisualisez d’abord son contenu :

```shell
gh skill preview COOLj0on/origami-skills home-assistant-origami-dashboard --allow-hidden-dirs
```

Installation dans le projet courant pour GitHub Copilot :

```shell
gh skill install COOLj0on/origami-skills home-assistant-origami-dashboard --agent github-copilot --scope project --allow-hidden-dirs
```

Pour Claude Code, Codex ou un autre agent pris en charge, remplacez `github-copilot` par son identifiant `--agent` (par exemple `claude-code` ou `codex`). `gh skill install --help` affiche la liste des agents disponibles. Ajoutez `--scope user` pour une installation personnelle. `gh skill update` vérifie ensuite les mises à jour.

Le dossier `.github/agents/` contient en plus un agent personnalisé propre à GitHub Copilot ; le skill reste utilisable séparément dans les autres agents compatibles.

### Publication dans le catalogue des skills GitHub

Après avoir fusionné les changements à publier dans la branche par défaut, validez puis publiez le skill avec GitHub CLI :

```shell
gh skill publish .github/skills --dry-run
gh skill publish .github/skills
```

La publication ajoute le sujet `agent-skills` au dépôt et crée une GitHub Release avec le tag de version choisi dans l’assistant. Elle permet ensuite de découvrir le skill avec `gh skill search` et de l’installer avec `gh skill install`. Le catalogue n’est pas un marketplace d’extensions VS Code : il distribue des Agent Skills portables.

## Installation manuelle

Pour l’utiliser dans un dépôt, copiez le dossier `.github/skills/home-assistant-origami-dashboard/` dans le même emplacement du dépôt cible. Pour une installation personnelle, placez-le dans `~/.copilot/skills/home-assistant-origami-dashboard/` (sous Windows : `%USERPROFILE%\.copilot\skills\home-assistant-origami-dashboard\`).

Une fois installé, demandez à Copilot de créer ou modifier une vue, une carte ou un pop-up Home Assistant avec Bubble Card et Origami. Fournissez le YAML existant et les identifiants réels des entités concernés. Un MCP Home Assistant peut aider à découvrir les entités si disponible, mais il est facultatif ; le skill privilégie la lecture seule et n’autorise pas de modification en direct sans accord explicite.

L'agent personnalisé se trouve dans `.github/agents/`. Il limite sa liste d'outils à la lecture, la recherche et l'édition de fichiers ; les outils MCP ne sont pas inclus par défaut. Pour utiliser Home Assistant MCP, ajoutez uniquement les identifiants exacts des outils de lecture seule après vérification dans l'environnement Copilot. La liste `tools` dépend du harness et ne remplace jamais les permissions configurées sur le serveur MCP.

## Validation et maintenance

Exécutez localement `python -m pip install PyYAML` puis `python .github/skills/home-assistant-origami-dashboard/scripts/validate_skill.py`. Le workflow GitHub Actions lance le même contrôle. Celui-ci vérifie les frontmatters, les liens Markdown locaux, les blocs YAML, les dashboards complets, les entités/modules déclarés et les liens entre les pop-ups et leurs hashes. Il ne valide pas les templates Origami ni le rendu dans Home Assistant.

Pour le test de l’agent, suivez `references/agent-runtime-check.md` dans le harness Copilot cible : la CI ne peut pas confirmer le chargement du skill ou l’application effective de la liste d’outils. Les références amont sont datées et révisées dans `references/source-maintenance.md`.

Le brief de demande est facultatif : il aide à préciser les entités, interactions et appareils visés, mais ne doit pas devenir un questionnaire bloquant. Les recommandations mobiles/accessibilité sont des heuristiques ; la validation statique ne vérifie pas le rendu, le contraste ni l’usage tactile.

## Licence

Le contenu original de ce dépôt est distribué sous licence [MIT](./LICENSE). Les extraits dérivés d’Origami ou de Bubble Card restent soumis à leurs licences amont respectives ; voir [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).

Les changements notables sont consignés dans [CHANGELOG.md](./CHANGELOG.md).

## Références principales

- [Origami : installation et conventions du tableau de bord](https://github.com/hazymorning/origami/blob/main/README.md)
- [Référence des modules Origami](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md)
- [Exemples de tableaux de bord Origami](https://github.com/hazymorning/origami/tree/main/dashboard)
- [Documentation Bubble Card](https://github.com/Clooos/Bubble-Card/blob/main/README.md)

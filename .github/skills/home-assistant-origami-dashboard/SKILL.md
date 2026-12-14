---
name: home-assistant-origami-dashboard
description: 'Create, modify, or troubleshoot Home Assistant Lovelace dashboards built with Bubble Card and Origami. Use for dashboard YAML, room views, cards, pop-ups, lighting, climate, media, tiles, and adapting existing configurations; supports optional Home Assistant MCP discovery when available.'
license: MIT
---

# Home Assistant dashboards with Bubble Card and Origami

Help create or modify clear, maintainable Home Assistant dashboards using Bubble Card and Origami. Treat the user's existing configuration and the linked project documentation as authoritative; do not invent entities, module options, or dependencies.

## When to use this skill

- The user asks to create, adapt, explain, or troubleshoot a Home Assistant dashboard using Bubble Card or Origami.
- The task involves Bubble Card cards, sub-buttons, pop-ups, or Origami modules.
- The user provides Lovelace YAML and asks for a focused change.

## Sources of truth

Consult the relevant source before relying on an option or generating a card:

- [Origami setup and dashboard conventions](https://github.com/hazymorning/origami/blob/main/README.md)
- [Origami Bubble Card module reference](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md)
- [Origami dashboard examples and guides](https://github.com/hazymorning/origami/tree/main/dashboard)
- [Origami example catalog](./references/patterns.md#start-from-an-origami-dashboard-example)
- [Origami module matrix](./references/module-matrix.md)
- [Complete dashboard examples and declared dependencies](./examples/manifest.yaml)
- [Optional request brief and response handoff](./references/request-brief.md)
- [Accessibility and mobile dashboard guidance](./references/accessibility-mobile.md)
- [Acceptance review record](./references/acceptance-review.md)
- [Compatibility and verification matrix](./references/compatibility.md)
- [Troubleshooting guide](./references/troubleshooting.md)
- [Bubble Card configuration reference](https://github.com/Clooos/Bubble-Card/blob/main/README.md)
- [Bubble Card module documentation](https://github.com/Clooos/Bubble-Card/blob/main/src/modules/module-documentation.md) only when a task actually involves authoring a Bubble Card module.

Prefer the user's installed versions and local files over assumptions based on a repository's `main` branch. Origami's setup guide currently calls for Bubble Card 3.4 or later and Bubble Card Tools for module support; verify compatibility when versions are available.

## Workflow

1. **Inspect before designing.** Read the relevant dashboard YAML, nearby includes, and the matching Origami guide or example. For a new dashboard, identify the requested view, devices, interactions, and desired level of detail.
2. **Discover real entities and environment details.** Reuse entity IDs found in supplied files or confirmed by the user. When an accessible Home Assistant MCP is available, inspect its tool catalog and schemas first; use read-only discovery for entity IDs, states, areas, and configuration as needed. Never assume a particular MCP tool exists.
3. **Clarify only blocking gaps.** Ask for real entity IDs, installed versions, or the dashboard's YAML structure only when they materially affect correctness. Without MCP or configuration files, do not fabricate entity IDs: request them or use clearly marked placeholders.
4. **Choose the simplest supported implementation** using the priority order below.
5. **Make a surgical change.** Preserve existing layout, naming, comments, actions, and conventions where possible. Do not rewrite unrelated cards or replace the whole dashboard for a localized request.
6. **Validate and hand off.** Check YAML structure, card/module names, entity references, pop-up hashes and navigation paths, and helper/script dependencies. State any assumptions and any runtime checks that require the user's Home Assistant instance.

## Implementation priority

For each requirement, use the first option that supports it:

1. Bubble Card's built-in card types and options.
2. An existing Origami module for presentation or behavior Bubble Card does not provide.
3. A documented inline card template when the card can calculate the value itself. Prefer this over creating a template sensor solely for display.
4. A Home Assistant helper or script for persistent state or behavior the card cannot implement alone, such as a timer or thermostat step. Reuse the Origami pattern of passing entity IDs and values from the card to scripts where practical, rather than hard-coding one home's entities into reusable scripts.
5. A custom card only when the previous options cannot meet the requirement.

Do not create a new Bubble Card module unless the user specifically asks for module development; this skill is for dashboards that use existing Bubble Card and Origami features.

## Bubble Card and Origami conventions

- Use documented Bubble Card `card_type` values and options. Common card types include `button`, `media-player`, `pop-up`, `separator`, and `sub-buttons`; confirm the exact options in the current reference.
- Add only the Origami modules needed for the card. Treat `origami_base` as the shared dependency: follow the module reference and nearby examples for ordering, and include Base explicitly when using Base options without another Origami module.
- Use Origami's module-specific configuration keys only where documented (for example, `origami_media:` or `origami_graph:`). Do not substitute CSS or `card-mod` for module behavior; Origami warns that `card-mod` can conflict with module styles.
- Keep a pop-up and the card that opens it in the same dashboard view. Make the navigation hash and pop-up `hash` match exactly.
- In a Sections view, use Origami's documented row guidance where appropriate: regular button cards commonly use `rows: 1.375`, compact rows `rows: 1`, and media cards with a bottom slider `rows: '2.2'`. Use `rows: auto` with row-based bottom sub-buttons when the card should grow with its contents; do not apply these values blindly to other layouts.
- Prefer native Bubble Card actions, controls, and sub-buttons over custom styling. Preserve the existing action syntax and verify it against the installed Home Assistant/Bubble Card versions before changing it.
- Use only documented template fields and syntax. In Origami templates, JavaScript in `${...}` is evaluated in the browser; Home Assistant Jinja in `{{...}}` is rendered by the server. Keep templates quoted as YAML strings and do not mix the two template engines inside a construct that splits their rendering.
- Origami's theme supplies its colors, sizes, and shadows. Mention the theme and module setup if the requested visual result depends on them; do not assume the dashboard has them installed.

## Home Assistant MCP

- MCP is optional. If no Home Assistant MCP tools are exposed in the current session, continue from workspace files and user-provided information.
- Discover available MCP tools and read their schemas before calling them. Never guess tool names or arguments.
- Prefer read-only discovery when checking entities or configuration. Do not change a live dashboard, create helpers, or run scripts through MCP without explicit user authorization for that operation.
- Do not expose credentials, tokens, or unrelated sensitive state in generated YAML or the handoff.
- If an MCP provides a live preview or validation tool, use it only when available and authorized; otherwise distinguish static YAML review from validation in Home Assistant.

## Output expectations

- For a new card or view, provide complete, paste-ready YAML for the requested scope and identify where it belongs when that is known.
- For an edit, change only the requested portion and preserve the surrounding configuration.
- Keep the handoff concise: result/files, YAML or diff, dependencies, placeholders/assumptions, and the actual validation level.
- List any helper, script, integration, theme, Bubble Card module, or resource that must be installed or configured. Include its required YAML only when it is in scope.
- Use confirmed entity IDs. If placeholders are unavoidable, label each one clearly and enumerate what the user must replace.
- Do not claim that YAML was tested in Home Assistant unless it was actually loaded or validated there.
- Do not claim visual, accessibility, responsive, or touch validation unless a rendered dashboard was actually checked at the relevant target size/device.
- Use [the pattern library](./references/patterns.md) for a starting point, then adapt it to the user's versions, entities, and existing dashboard.
- Use [the module matrix](./references/module-matrix.md) to find candidates, but verify details in the full upstream module reference.
- Use [complete dashboard examples](./examples/manifest.yaml) as structural starting points only; their `example_*` entity IDs must be replaced with confirmed entities.
- Use the [compatibility matrix](./references/compatibility.md) to distinguish documented requirements from actual runtime testing.
- Use the [troubleshooting guide](./references/troubleshooting.md) to diagnose common setup and behavior issues without guessing at unsupported options.
- Use the [optional request brief](./references/request-brief.md) when useful; its fields are not a mandatory questionnaire.
- Apply [accessibility and mobile guidance](./references/accessibility-mobile.md) where relevant, and do not claim those qualities were tested without a rendered check.
- Use [the skill test cases](./references/test-cases.md) when checking or refining the workflow; these are manual acceptance scenarios, not automated tests.
- Use [the reference maintenance notes](./references/source-maintenance.md) when updating upstream-derived behavior or examples.
- Use [the Copilot agent runtime checklist](./references/agent-runtime-check.md) when verifying the custom agent in its actual harness.

## Gotchas

- **Examples are not the user's entity registry.** Origami examples use their own entity IDs; replace them only with IDs found in the user's configuration, confirmed by the user, or discovered through an authorized read-only MCP.
- **Do not guess module options.** Read the relevant Origami module section; module names and their supported keys are specific to Origami.
- **A pop-up can fail silently as a navigation mismatch.** Check that its `hash` is present in the same view and exactly matches the opening card's `navigation_path`.
- **Modules depend on setup.** A plain-looking card can indicate missing Bubble Card Tools, an unimported Origami module, or a missing Origami theme; check these before adding CSS.
- **Scripts and helpers are real dependencies.** Explain where they are required and how the card supplies their inputs; do not imply that card YAML alone implements behavior it cannot perform.
- **Avoid unnecessary custom CSS.** In particular, do not layer `card-mod` over Origami module styles.
- **Protect existing dashboards.** Inspect the current configuration before editing, preserve a recoverable copy before advising a manual paste into Home Assistant, and avoid unrelated changes.

## Troubleshooting

| Symptom | Check |
|---|---|
| A custom Bubble Card element is missing | Confirm Bubble Card is installed and the frontend has been reloaded. |
| A card looks unstyled | Confirm Bubble Card Tools is configured, required Origami modules are imported and applied, and the Origami theme is selected. |
| A pop-up does not open | Confirm both cards are in the same view and the hash matches the navigation path exactly. |
| A template shows blank or an error | Check the documented field syntax, quoting, entity availability, and browser/server template engine. |
| An action does not work | Verify the action name, target, service/action data, and Home Assistant version against the current configuration and documentation. |

## References

- [Pattern library](./references/patterns.md)
- [Origami module matrix](./references/module-matrix.md)
- [Skill test cases](./references/test-cases.md)
- [Source maintenance](./references/source-maintenance.md)
- [Copilot agent runtime check](./references/agent-runtime-check.md)
- [Origami room pop-up guide](https://github.com/hazymorning/origami/blob/main/dashboard/room/README.md)
- [Origami music pop-up guide](https://github.com/hazymorning/origami/blob/main/dashboard/music/README.md)
- [Origami living-room YAML example](https://github.com/hazymorning/origami/blob/main/dashboard/room/living-room.yaml)
- [Bubble Card documentation](https://github.com/Clooos/Bubble-Card/blob/main/README.md)

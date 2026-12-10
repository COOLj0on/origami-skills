# Third-party notices

The repository's [MIT License](./LICENSE) applies only to original material created for this repository. It does not replace or override licenses for third-party material.

## Origami

Some YAML patterns and dashboard examples in this repository are based on or adapted from [hazymorning/origami](https://github.com/hazymorning/origami), whose repository declares **AGPL-3.0**. Those Origami-derived portions remain subject to the upstream license and are not relicensed under this repository's MIT License.

Upstream license: [AGPL-3.0](https://github.com/hazymorning/origami/blob/main/LICENSE)

## Bubble Card

Some configuration patterns refer to or are adapted from [Clooos/Bubble-Card](https://github.com/Clooos/Bubble-Card), whose repository declares **MIT**. Any material copied from that project remains subject to its upstream copyright and license notices.

Upstream license: [MIT](https://github.com/Clooos/Bubble-Card/blob/main/LICENSE)

## Attribution and scope

- The table identifies files containing patterns or examples informed by upstream projects. It does not claim that every word or line in those files is third-party material; only the relevant configuration patterns, module options, and any directly adapted snippets are in scope.

| Repository file | Upstream project and source | License applying to upstream-derived portions |
|---|---|---|
| `.github/skills/home-assistant-origami-dashboard/references/patterns.md` — Origami module configuration patterns and dashboard examples | [Origami module reference](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md), [room dashboard](https://github.com/hazymorning/origami/tree/main/dashboard/room), [music dashboard](https://github.com/hazymorning/origami/tree/main/dashboard/music), [fan dashboard](https://github.com/hazymorning/origami/tree/main/dashboard/fan), [favorites tiles](https://github.com/hazymorning/origami/blob/main/dashboard/favorites/tiles.yaml), [climate table](https://github.com/hazymorning/origami/blob/main/dashboard/climate-table/card.yaml) | Origami: AGPL-3.0 |
| `.github/skills/home-assistant-origami-dashboard/examples/room-dashboard.yaml` — room controls, climate/media modules, and pop-up structure | [Origami room example](https://github.com/hazymorning/origami/blob/main/dashboard/room/living-room.yaml), [Origami room guide](https://github.com/hazymorning/origami/blob/main/dashboard/room/README.md), [Origami module reference](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md) | Origami: AGPL-3.0; Bubble Card-derived configuration portions: MIT |
| `.github/skills/home-assistant-origami-dashboard/examples/overview-dashboard.yaml` — Origami tiles and graph module configuration | [Origami favorites tiles](https://github.com/hazymorning/origami/blob/main/dashboard/favorites/tiles.yaml), [Origami room graph example](https://github.com/hazymorning/origami/blob/main/dashboard/room/living-room.yaml), [Origami module reference](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md) | Origami: AGPL-3.0; Bubble Card-derived configuration portions: MIT |

- Bubble Card syntax and general card configuration are also documented in [Clooos/Bubble-Card](https://github.com/Clooos/Bubble-Card), which declares MIT. The table marks where its configuration conventions are used alongside Origami patterns; it does not assert that every Bubble Card YAML fragment is copied from upstream.
- The module matrix and other explanatory prose summarize documented behavior and link to upstream references; they are not represented as copied source code.
- Entity IDs in this repository's examples are illustrative placeholders.
- When redistributing an upstream-derived snippet, verify the current upstream license and preserve any notices required by it.
- The upstream license identifiers above were checked from GitHub repository license metadata on 2026-12-10; consult each upstream repository for its complete current terms.

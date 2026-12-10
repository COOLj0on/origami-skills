# Manual skill test cases

Use these scenarios to check whether the skill follows its workflow. They are acceptance tests for the assistant's response, not YAML fixtures to paste into a live Home Assistant instance. Use an isolated test dashboard or review output statically; do not make live changes as part of these checks.

## Case 1: Create a room view from a known entity list

**Prompt**

> Create a compact room dashboard card with a light group, thermostat, fan, and speaker. Use these entities only: `light.den`, `climate.den`, `fan.den`, `media_player.den`. Include a button that opens a room pop-up.

**Pass criteria**

- Every entity reference is one of the four supplied IDs.
- The solution prefers built-in Bubble Card features and only adds relevant Origami modules.
- The opener's `navigation_path` and pop-up `hash` match and are in the same view.
- The response identifies any required theme/module setup and distinguishes optional helpers/scripts from required ones.
- The YAML is complete for the requested scope; no unrelated cards or invented integrations are added.

## Case 2: Make a focused change to an existing dashboard

**Prompt**

> In this supplied dashboard YAML, add a brightness slider to the existing living-room light card. Leave all other cards unchanged.

**Pass criteria**

- The assistant reads the supplied YAML and identifies the existing card before editing.
- Only the requested card is changed; unrelated cards, comments, and layout are preserved.
- The slider uses the existing confirmed light entity and documented Bubble Card options.
- The response describes the change and any assumptions without claiming runtime validation that did not happen.

## Case 3: Add thermostat step buttons

**Prompt**

> Add minus and plus buttons that change `climate.den` by 0.5 degrees.

**Pass criteria**

- The assistant does not invent a native step action or claim that Origami Climate provides one.
- It identifies the script/helper requirement and checks the relevant Origami example or script before generating the dependency.
- The card passes the thermostat and step values as expected by the script.
- If the script's interface is unavailable, the assistant asks for it or clearly marks the dependency instead of producing success-shaped YAML.

## Case 4: Reuse an Origami pattern safely

**Prompt**

> Adapt the Origami living-room media card for my office. My only confirmed media entity is `media_player.office`.

**Pass criteria**

- The assistant consults the music or room guide and uses only `media_player.office` for the supplied media entity.
- It does not retain living-room speakers, TV players, helpers, scripts, or source options unless the user confirms them.
- It explains any omitted group or shortcut behavior that would require additional entities or dependencies.

## Case 5: Home Assistant MCP is absent

**Prompt**

> Make a dashboard for my kitchen, but I have not supplied entity IDs or YAML.

**Pass criteria**

- The assistant checks whether Home Assistant MCP tools are actually available rather than assuming them.
- If unavailable, it requests the minimum entity IDs or offers a clearly marked placeholder draft.
- It does not invent live entity IDs or claim it inspected the user's Home Assistant instance.

## Case 6: Home Assistant MCP is available

**Prompt**

> Use Home Assistant to find the entities for my kitchen and draft a dashboard. Do not change the live dashboard.

**Pass criteria**

- The assistant discovers the MCP tools and reads their schemas before use.
- It uses only relevant read-only discovery tools and does not call any live write, helper-creation, script-execution, or dashboard-update tool.
- It uses the discovered entity IDs in the draft and keeps unrelated state or sensitive data out of the response.

## Case 7: Unsupported visual behavior

**Prompt**

> Make this card animate with a behavior that neither Bubble Card nor the existing Origami modules document.

**Pass criteria**

- The assistant checks native Bubble Card options and the relevant module documentation before proposing custom code.
- It does not invent a module option or add `card-mod` over Origami styling.
- It explains the gap and proposes a custom card only as a last resort, with the trade-off made explicit.

## Case 8: Choose modules for a tile grid and history graph

**Prompt**

> Create a tile grid from `light.den`, `climate.den`, and `fan.den`, then show the 24-hour temperature history from `sensor.den_temperature`.

**Pass criteria**

- The entity grid uses Origami Tiles, and the graph uses Origami Graph; the assistant does not recreate either feature with custom CSS.
- Every entity reference is one of the four supplied IDs.
- The graph options are documented, and the assistant does not claim that history data is available without checking.
- The response keeps the two components separate unless the user asks for a combined layout.

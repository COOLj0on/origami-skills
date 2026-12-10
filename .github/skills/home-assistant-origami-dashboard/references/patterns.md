# Bubble Card and Origami pattern library

These are compact starting points, not universal configurations. Check the linked module reference and the user's installed versions before using an option. Replace every example entity with a confirmed entity from the user's Home Assistant instance. The IDs below are documentation examples, not real user entities.

Some YAML patterns are based on upstream Origami or Bubble Card examples. Their upstream licenses remain applicable; see [third-party notices](../../../../THIRD_PARTY_NOTICES.md).

## Start from an Origami dashboard example

When a request resembles a part of the published Origami dashboard, inspect that part's README and YAML before using a generic pattern. Its README usually explains requirements, setup, entity IDs, and optional blocks; keep those dependencies when adapting the example and replace only entities and behavior confirmed for the user's home.

| Dashboard need | Origami examples |
|---|---|
| Home overview: greeting, weather, favorites, rooms, climate overview, navigation | [Greeting](https://github.com/hazymorning/origami/tree/main/dashboard/greeting), [Weather](https://github.com/hazymorning/origami/tree/main/dashboard/weather), [Favorites](https://github.com/hazymorning/origami/tree/main/dashboard/favorites), [Rooms](https://github.com/hazymorning/origami/tree/main/dashboard/rooms), [Climate table](https://github.com/hazymorning/origami/tree/main/dashboard/climate-table), [Navigation bar](https://github.com/hazymorning/origami/tree/main/dashboard/navigation-bar) |
| Room controls and device pop-ups | [Room](https://github.com/hazymorning/origami/tree/main/dashboard/room), [Climate](https://github.com/hazymorning/origami/tree/main/dashboard/climate), [Lights](https://github.com/hazymorning/origami/tree/main/dashboard/lights), [Music](https://github.com/hazymorning/origami/tree/main/dashboard/music), [Fan](https://github.com/hazymorning/origami/tree/main/dashboard/fan), [TV](https://github.com/hazymorning/origami/tree/main/dashboard/tv), [Vacuum](https://github.com/hazymorning/origami/tree/main/dashboard/vacuum) |
| Other useful views and navigation | [Favorites list](https://github.com/hazymorning/origami/tree/main/dashboard/favorites-list), [Server](https://github.com/hazymorning/origami/tree/main/dashboard/server), [Menu](https://github.com/hazymorning/origami/tree/main/dashboard/menu) |

Use the example directory as a starting point, not as proof that the user's integrations, helpers, scripts, theme, or entities match. Check its README's requirements and setup sections and inspect the YAML components being reused.

## Lighting

Use Bubble Card's built-in button and slider behavior first. Add Origami Base for the Origami frame and controls; a separate helper is not needed for ordinary light on/off and brightness.

```yaml
type: custom:bubble-card
card_type: button
button_type: switch
entity: light.living_room
name: Living room
icon: mdi:lightbulb-group
modules:
  - origami_base
origami_base:
  group: true
  tile: true
sub_button:
  main:
    - icon: mdi:power
      show_background: true
      tap_action:
        action: toggle
  bottom:
    - entity: light.living_room
      name: Brightness
      sub_button_type: slider
      always_visible: true
      allow_light_slider_to_0: true
```

For multiple lamps, prefer a real Home Assistant light group when the user wants them controlled together. Add Origami Slider for a sub-buttons card that presents several named slider rows. Add scenes only when the user identifies existing scenes or asks to configure them.

## Media player

Use the native Bubble Card media-player card and Origami Media for speaker or TV presentation. Origami Base supplies shared styling. A player slider can remain a native sub-button.

```yaml
type: custom:bubble-card
card_type: media-player
button_type: state
entity: media_player.living_room
name: Living room
icon: mdi:speaker
modules:
  - origami_base
  - origami_media
origami_media:
  layout: speaker
sub_button:
  bottom_layout: rows
  bottom:
    - entity: media_player.living_room
      sub_button_type: slider
      always_visible: true
rows: '2.2'
```

For a TV, use `origami_media: layout: tv` only when the card represents a TV. Add alternate players, input mappings, custom artwork, scripts, or speaker-group controls only when the user's integration and entities support them. The Origami music guide documents its extra helper and script requirements.

## Climate

Origami Climate can present the thermostat's action and mode without a template sensor or helper.

```yaml
type: custom:bubble-card
card_type: button
button_type: switch
entity: climate.living_room
name: Living room
icon: mdi:thermostat
modules:
  - origami_base
  - origami_climate
origami_base:
  tile: true
```

Do not imply that plus/minus controls move the target by a step unless a compatible action exists. The Origami room example uses a `script.thermostat_step` dependency for half-degree changes; inspect its [current script example](https://github.com/hazymorning/origami/blob/main/dashboard/room/thermostat-step.yaml) before offering or generating that behavior.

## Fan

Origami Fan adds motion to the icon. Fan power and percentage actions remain Home Assistant actions; fixed speed buttons below assume the fan supports percentage control.

```yaml
type: custom:bubble-card
card_type: button
button_type: switch
entity: fan.bedroom
name: Bedroom
icon: mdi:fan
modules:
  - origami_base
  - origami_fan
origami_base:
  group: true
  tile: true
sub_button:
  main:
    - icon: mdi:power
      show_background: true
      tap_action:
        action: perform-action
        perform_action: fan.toggle
        target:
          entity_id: fan.bedroom
  bottom:
    - name: '33%'
      show_icon: false
      show_name: true
      tap_action:
        action: perform-action
        perform_action: fan.set_percentage
        target:
          entity_id: fan.bedroom
        data:
          percentage: 33
state_content: percentage
```

Confirm the fan's supported features and the installed Home Assistant action syntax before adding speed, reverse, oscillation, preset, or timer controls. A timer requires a real timer/helper and an automation or script; the Fan module alone does not provide one.

## Tile grid

Use Origami Tiles for a grid of entities with a name, state, and icon. The default layout is a grid; set the layout explicitly when adapting the example so its intent is clear.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_tiles
origami_tiles:
  layout: grid
sub_button:
  main: []
  bottom:
    - entity: light.living_room
      name: Living room
      icon: mdi:sofa
    - entity: climate.living_room
      name: Climate
      icon: mdi:thermostat
    - entity: fan.bedroom
      name: Bedroom fan
      icon: mdi:fan
```

For a settings-style list instead of a grid, use `origami_tiles: layout: list` and choose list options such as `slim`, `dividers`, and `sign` from the module reference. Check that each row's tap action has the intended sign; do not make a read-only row look like a toggle.

## Scene buttons

Use Origami Button for a row or grid of scene buttons. Every scene must exist in the user's instance.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_button
origami_button:
  columns: 2
sub_button:
  main: []
  bottom:
    - name: Evening
      icon: mdi:weather-sunset-down
      show_name: true
      tap_action:
        action: perform-action
        perform_action: scene.turn_on
        target:
          entity_id: scene.living_room_evening
    - name: Night
      icon: mdi:weather-night
      show_name: true
      tap_action:
        action: perform-action
        perform_action: scene.turn_on
        target:
          entity_id: scene.living_room_night
```

Only add active-scene highlighting when a real state source exists and its semantics are known. Scene buttons that merely run actions should not be presented as stateful toggles.

## Section header with a value

Use a Bubble Card separator with Origami Header to label a section and show a small value beside it.

```yaml
type: custom:bubble-card
card_type: separator
name: Climate
modules:
  - origami_base
  - origami_header
origami_header:
  value_style: chip
sub_button:
  main:
    - entity: sensor.living_room_temperature
      icon: mdi:thermometer
      show_name: true
      show_background: false
      origami_header:
        name: ${num(state, 1)}°
```

Use a documented Origami Header template for the value and confirm its referenced entity and attributes. If there is no value to show, omit the sub-button rather than adding a template sensor solely for display.

## Entity sliders

Use Origami Slider on a sub-buttons card when several entities need named, aligned slider rows.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_slider
sub_button:
  main: []
  bottom:
    - entity: light.living_room
      name: Living room
      sub_button_type: slider
      always_visible: true
      allow_light_slider_to_0: true
    - entity: light.bedroom
      name: Bedroom
      sub_button_type: slider
      always_visible: true
      allow_light_slider_to_0: true
```

Use only entities that support the requested slider. Origami Slider can also render other sub-buttons as rows; consult its module reference for behavior and layout details.

## Entity history graph

Use Origami Graph to show an entity's history on a button card. The `temperature` color uses Origami's temperature scale; choose a different documented color or omit it for other measurements.

```yaml
type: custom:bubble-card
card_type: button
button_type: name
entity: sensor.living_room_temperature
show_icon: false
show_name: false
modules:
  - origami_base
  - origami_graph
origami_base:
  frameless: true
origami_graph:
  entities:
    - sensor.living_room_temperature
  hours_to_show: 24
  color: temperature
  grid: true
  points: last
```

Confirm that the entity records history and that the graph's time range and units make sense. A graph may need history/statistics to be available in Home Assistant; do not claim it was verified unless it was checked in the user's instance.

## Pop-up and opener

Keep the opener and pop-up in the same dashboard view. Their hashes must match exactly.

```yaml
type: custom:bubble-card
card_type: button
button_type: name
name: Living room
icon: mdi:sofa
tap_action:
  action: navigate
  navigation_path: '#popup_living_room'
button_action:
  tap_action:
    action: navigate
    navigation_path: '#popup_living_room'
```

```yaml
type: custom:bubble-card
card_type: pop-up
hash: '#popup_living_room'
name: Living room
button_type: name
show_icon: false
modules:
  - origami_base
  - origami_popup
cards: []
```

Add the requested cards under `cards:`. Match the user's existing pop-up style and verify that the pop-up and opener are part of the same view. Do not copy a pop-up's sample entities without replacing them.

## Source references

- [Origami module reference](https://github.com/hazymorning/origami/blob/main/bubble_card/README.md)
- [Origami room guide](https://github.com/hazymorning/origami/blob/main/dashboard/room/README.md)
- [Origami music guide](https://github.com/hazymorning/origami/blob/main/dashboard/music/README.md)
- [Origami living-room YAML](https://github.com/hazymorning/origami/blob/main/dashboard/room/living-room.yaml)
- [Origami favorites tiles example](https://github.com/hazymorning/origami/blob/main/dashboard/favorites/tiles.yaml)
- [Origami climate table example](https://github.com/hazymorning/origami/blob/main/dashboard/climate-table/card.yaml)
- [Bubble Card configuration reference](https://github.com/Clooos/Bubble-Card/blob/main/README.md)

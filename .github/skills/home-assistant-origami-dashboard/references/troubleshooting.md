# Dashboard troubleshooting guide

Start with the exact symptom and inspect the existing dashboard before changing configuration. Confirm installed versions and resources where relevant. Do not layer custom CSS over Origami styling as a first fix.

| Symptom | Checks | Safe next step |
|---|---|---|
| Bubble Card type is missing or shown as an unknown card | Confirm Bubble Card is installed as a frontend resource, the resource URL is correct, and the frontend has been reloaded. Check browser console errors if available. | Correct the resource or reload the frontend; do not replace the card with an unrelated custom card before confirming installation. |
| Origami module options appear to do nothing | Confirm Bubble Card Tools is installed/configured, the module is imported and listed on the card, and Origami Base/setup requirements are met. | Compare the card with the module's current upstream example and check the installed Origami version. |
| Card looks plain or has unexpected colors | Check that the required Origami modules are loaded and the Origami theme is selected. Verify whether the chosen module provides the styling being expected. | Fix the missing module/theme setup before considering any styling override. |
| Pop-up does not open | Confirm opener and pop-up are in the same dashboard view; compare `navigation_path` and `hash` character-for-character, including `#`; check for duplicate hashes. | Use the static validator for repository examples, then inspect the user's actual view and installed Bubble Card behavior. |
| Template is blank or displays an error | Check entity/attribute availability, template field names, quoting, and whether the expression is browser JavaScript (`${...}`) or Home Assistant Jinja (`{{...}}`). | Test the documented expression with a confirmed entity. Do not mix the two template engines in a field that splits their rendering. |
| Slider or action is unavailable | Check that the entity supports the requested feature and verify action syntax against the installed Home Assistant and Bubble Card versions. | Retain native Bubble Card controls where possible; avoid assuming every light/fan/climate entity supports the same features. |
| Graph is empty | Confirm the entity exists, has the expected unit/state, and Home Assistant Recorder/history or statistics contain data for the requested period. | Check history in Home Assistant and use a shorter range for diagnosis; YAML parsing cannot establish that data exists. |
| Scene, script, or helper action fails | Confirm the target entity/service exists, required helper/script has been configured, arguments match its documented interface, and permissions allow the action. | Test the dependency independently. Do not claim a card alone implements timer or thermostat-step behavior. |
| YAML loads but the card layout is wrong | Check the card type, nesting, `sub_button` placement, and view layout rules; compare with the current module example. | Make the smallest structural correction and validate in a non-production dashboard before replacing a live view. |

## Evidence boundary

The repository validator checks YAML syntax, example entity/module declarations, and hash-to-pop-up consistency. It cannot verify installed resources, frontend rendering, Home Assistant entity capabilities, action execution, template results, or history data. See the [compatibility matrix](./compatibility.md) for the verification boundary.

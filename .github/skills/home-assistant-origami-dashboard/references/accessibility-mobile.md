# Accessibility and mobile dashboard guidance

Use these checks when creating or revising a view. They are design heuristics, not a guarantee of accessibility or a substitute for testing the rendered dashboard with its users and devices.

## Readability and interaction

- Give controls clear names; do not rely on an icon alone when the action or target would be ambiguous.
- Keep primary actions easy to distinguish from secondary status information.
- Do not use color as the only way to communicate state. Pair it with a label, icon, or readable state where the card supports one.
- Avoid dense rows of small controls. Prefer fewer, clearly grouped actions and use a pop-up for secondary controls when appropriate.
- Preserve visible feedback for state and actions using documented Bubble Card or Origami options; do not invent styling flags.
- Consider contrast and text legibility in both light and dark themes. Verify against the actual selected theme when a rendered preview is available.

## Phone and touch layouts

- Ask for the target device only when it affects the layout; otherwise choose a conservative layout and state the assumption.
- On phone-sized views, prioritize frequent controls and current status; move less-used controls into an in-view pop-up or a secondary view.
- Avoid layouts that depend on hover, pointer precision, or a wide viewport.
- Use Sections row sizing guidance only for Sections views and only where documented; do not copy row values blindly into another view type.
- Keep pop-up openers and pop-ups in the same view with matching hashes, and ensure the opener's purpose is understandable.

## Limits

- Static YAML checks cannot assess text readability, color contrast, touch target size, screen-reader announcements, or responsive rendering.
- When no preview or target hardware is available, describe these as design considerations, not as verified accessibility or mobile compatibility.

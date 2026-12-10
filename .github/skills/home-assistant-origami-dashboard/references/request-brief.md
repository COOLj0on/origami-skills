# Dashboard request brief

Use this as an optional copy-and-fill prompt. Omit unknown details; do not make the user complete every field before starting. Ask only for information that materially changes correctness or layout.

```text
Help me with a Home Assistant dashboard using Bubble Card and Origami.

Task: [create / modify / troubleshoot]
Target view or card: [name, URL/path, or short description]
Target device: [phone / tablet / desktop / mixed / unknown]
View type or density: [Sections / Masonry / other / unknown]
Entities confirmed for this task:
- [domain.entity_id] — [purpose or room]
Desired controls or interactions:
- [quick actions, sliders, pop-up, graph, etc.]
Existing YAML or relevant files: [paste or path, if modifying]
Installed versions: [Home Assistant / Bubble Card / Origami, if known]
Working mode: [advice / YAML draft / workspace edit]
Constraints or preferences: [optional]
```

## How to use the brief

- Treat each field as optional unless correctness depends on it. If entity IDs are missing, discover them only through an available, authorized read-only Home Assistant MCP or ask for them; placeholders must be visibly marked.
- For a focused edit, the existing YAML and target card matter more than a full device inventory.
- Ask about target device or layout only when the choice materially changes structure, density, or interactions. Otherwise select a conservative documented default and state it.
- Never interpret this brief as permission to edit a live Home Assistant instance or call services. Obtain explicit, scoped confirmation before any live state-changing operation.

## Expected handoff

Keep the final response concise and include only applicable items:

1. **Result** — what was drafted, changed, or diagnosed; identify files for workspace edits.
2. **YAML or diff** — provide paste-ready YAML for a draft, or summarize the focused diff for an edit.
3. **Dependencies** — required themes, modules, integrations, helpers, scripts, or resources; distinguish required from optional.
4. **Entities and assumptions** — list placeholders to replace and material assumptions; do not repeat unrelated entity state.
5. **Validation level** — say whether the result received static inspection, parser validation, or live Home Assistant verification. State what remains unverified.

Do not claim a visual render, action, or live configuration was verified unless it actually was.

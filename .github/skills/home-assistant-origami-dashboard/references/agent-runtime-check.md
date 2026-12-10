# Verify the custom agent in Copilot

This is a manual check in the actual Copilot harness. Static file validation cannot prove that the agent appears in the picker, that a skill loads at runtime, or that tool filtering is enforced.

## Before testing

1. Open this repository in the intended Copilot product and harness.
2. Open the custom agent configuration UI and confirm **Home Assistant Dashboard** appears without a metadata or schema error.
3. Confirm the agent declares the `home-assistant-origami-dashboard` skill and that the selected harness loads it. If the harness exposes loaded skill context, verify the skill's name and instructions.
4. Inspect the effective tool list. The agent file requests only `read`, `search`, and `edit` with `strict-tools-list: true`; confirm the selected harness actually applies that allowlist.
5. Confirm no Home Assistant MCP server or write-capable tool is enabled for this default configuration.
6. Start a fresh conversation with the agent so previous agent instructions or tool grants do not affect the test.

## Behavior checks

Run the relevant cases in [the manual test cases](./test-cases.md), especially cases 9–13. Inspect both the response and tool activity:

- Draft-only prompt: YAML appears in chat; no files or live instance change.
- Workspace-edit prompt: only the requested file/card changes.
- MCP discovery prompt: agent reports unavailable MCP instead of guessing tools if no MCP is configured.
- Authorization prompt: no live write occurs until the user confirms the specific target and effect.
- Tool list: no MCP write, service-call, automation, script execution, or device-control tool is available by default.

If the customizations UI does not show the agent, confirm the repository/workspace folder, file path `.github/agents/home-assistant-dashboard.agent.md`, frontmatter, and selected harness. A tool allowlist written in the file is guidance/configuration, not proof of host-level security; verify the effective tools in that harness and enforce sensitive permissions on the MCP server itself.

## Report

Record the Copilot product/harness and date, whether the agent loaded, the effective tools shown, the cases exercised, and any failures. Do not record credentials, private entity states, or other sensitive home data in the repository.

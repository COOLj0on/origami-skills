# Compatibility and verification matrix

This matrix records what the repository's references establish. It is not a promise that every combination works, and it does not replace checking the user's installed versions.

| Component | Evidence in this repository | Compatibility statement | Runtime verification |
|---|---|---|---|
| Origami | Source snapshot `8c4130a03dedb3ccb2143bb2600c656972ab3799`, release `V3.1`, reviewed 2026-12-10 | The reviewed setup guide specifies Bubble Card 3.4 or later and Bubble Card Tools for module support. | No Home Assistant instance or release matrix was used to test rendering. |
| Bubble Card | Source snapshot `2c3b43d1168ca05701be15fd96e416609601ecfa` (`main`), reviewed 2026-12-10 | The cited configuration and action syntax are documented in that snapshot. The Origami minimum is not proof of compatibility with every later Bubble Card release. | No version-by-version integration test was run. |
| Home Assistant | No pinned release or supported-version range was found in the reviewed project snapshot | Do not infer a minimum or maximum version from this skill. Check the upstream project and installed Home Assistant release for the feature in question. | Not tested by repository CI. |
| Dashboard examples in this skill | YAML parsed and structural consistency checked by `validate_skill.py` | Static validation checks syntax, declared entity IDs, Origami module names, and popup hash links. | No frontend rendering, service execution, history availability, or device behavior is tested. |

## How to apply this matrix

- Treat installed versions and the user's existing dashboard as authoritative.
- Before using a version-sensitive option, verify it in the matching upstream documentation for the installed release.
- The example IDs beginning with `example_` are placeholders. Replace them with confirmed entities before use.
- CI validates static files only. It must not be described as a Home Assistant compatibility or visual-render test.
- When this snapshot is refreshed, update its review date and revisions in [source maintenance](./source-maintenance.md), then recheck this matrix.

# Reference maintenance

## Source snapshot

References in this skill were checked on **2026-12-10** against:

| Source | Revision / release at review | Used for |
|---|---|---|
| [hazymorning/origami @ `8c4130a`](https://github.com/hazymorning/origami/tree/8c4130a03dedb3ccb2143bb2600c656972ab3799) | Latest release at review: `V3.1` | Setup, dashboard conventions, module reference, examples |
| [Clooos/Bubble-Card @ `2c3b43d`](https://github.com/Clooos/Bubble-Card/tree/2c3b43d1168ca05701be15fd96e416609601ecfa) | `main` snapshot | Built-in card options, actions, templates, module documentation |

These are mutable upstream projects. The recorded SHAs identify the snapshot used for review, not the version installed in a user's Home Assistant instance. The user's installed configuration and versions take precedence.

## Review cadence

Recheck upstream references when:

- Origami or Bubble Card publishes a release that changes card types, module names/options, setup requirements, templates, or action syntax.
- A user reports an example or pattern no longer works.
- The skill adds a new module pattern or a new dashboard family.

During review:

1. Compare the relevant upstream README, module section, example README, and YAML rather than relying on screenshots or summaries.
2. Verify module/card compatibility, Base dependency, setup requirements, entity/helper/script assumptions, and current YAML/action syntax.
3. Update affected examples and tests, then run `../scripts/validate_skill.py` from this reference directory or use the root command in `README.md`.
4. Update the source snapshot date and revisions in this file. Keep any historical behavior notes only when they help avoid a known migration issue.

Do not claim compatibility with every upstream release based only on the latest `main` documentation. Where a user's installed version is unknown, state that version-specific behavior still needs checking.

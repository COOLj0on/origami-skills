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

## Update procedure

1. Identify the specific claim, example, or option that needs review. Do not refresh unrelated sections just because upstream `main` moved.
2. Check the upstream release notes and the relevant official setup page, module section, example README, and YAML at the same revision. Prefer a tagged release when the user's installed version is known; otherwise record the exact commit/release inspected.
3. Compare the old and new behavior. Verify prerequisites, card types, module names/options, entity/helper/script assumptions, and action/template syntax. Do not infer a breaking change from a changed example alone.
4. Update only affected patterns, complete examples, compatibility notes, troubleshooting entries, and acceptance cases. Keep entity IDs as placeholders unless sourced from a confirmed test instance.
5. Record the review date, source URL, exact SHA or release tag, and scope checked in the source snapshot below. If a source cannot be verified, state that explicitly instead of claiming compatibility.
6. Run the repository validator from the repository root:

   ```sh
   python .github/skills/home-assistant-origami-dashboard/scripts/validate_skill.py
   ```

7. Review the diff for unsupported options, stale claims, broken local links, and any wording that overstates static validation. Do not describe the change as rendered or runtime-tested unless that was actually done.

### Review record

| Date | Source and revision | Scope checked | Files updated | Runtime render checked |
|---|---|---|---|---|
| 2026-12-10 | Origami `8c4130a03dedb3ccb2143bb2600c656972ab3799` (`V3.1`); Bubble Card `2c3b43d1168ca05701be15fd96e416609601ecfa` (`main`) | Setup, modules, examples, card/action references | Initial repository snapshot | No |

During each review:

- Compare upstream source files rather than relying on screenshots or summaries.
- Verify module/card compatibility, Base dependency, setup requirements, entity/helper/script assumptions, and current YAML/action syntax.
- Update the source snapshot date and revisions. Keep historical behavior notes only when they help avoid a known migration issue.

Do not claim compatibility with every upstream release based only on the latest `main` documentation. Where a user's installed version is unknown, state that version-specific behavior still needs checking.

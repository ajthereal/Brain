---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the ui-build-pipeline skill instructions"
aliases: []
links: ["[[ui-build-pipeline]]"]
---
# Ui build pipeline (source backup)

> Verbatim backup of the ui-build-pipeline skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "ui-build-pipeline"
description: "Use when building or redesigning any website, page, landing page or web app UI for AJ: runs UI UX Pro Max, Frontend Design, Impeccable, Web Design Guidelines, then Webapp Testing in order."
---

# UI Build Pipeline

Run these skills in this order for any new page, app screen or redesign. Load each with the Skill tool when its step starts.

1. **ui-ux-pro-max: create the design system.** Run `--design-system` for the product (and `--stack` if one is known). Persist it next to the project (MASTER.md + tokens) so later pages reuse it.
2. **frontend-design: a bold, memorable direction.** Pick one clear aesthetic on top of that system. Show AJ a short direction or mockup first and wait for his pick, unless he said "build it". Then build.
3. **impeccable: critique + polish.** Run `critique`, then `polish` on what was built.
4. **web-design-guidelines: audit + fix usability.** Fetch Vercel's guidelines, list findings as `file:line`, and fix them.
5. **webapp-testing: screenshot and fix.** Serve the page, screenshot it at iPhone (390px) and iPad (1024px) widths, and fix anything broken before delivering.

AJ's standing rules still apply: English UI, no AI-slop or templated look, real faces/stories/results, plain error messages (never fail silently), and he only uses iPhone and iPad.

For a small tweak (one button, one colour), skip to steps 3–5 only.
``````

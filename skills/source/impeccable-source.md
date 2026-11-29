---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the impeccable skill instructions"
aliases: []
links: ["[[impeccable]]"]
---
# Impeccable (source backup)

> Verbatim backup of the impeccable skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "impeccable"
description: "Design, redesign, critique, audit, polish or animate a frontend (websites, landing pages, dashboards, app UI, components, DESIGN.md) with Impeccable's commands and craft rules."
---

# Impeccable (pbakaus/impeccable)

This is a loader. The real skill (its command playbooks in `reference/`, the craft floor, and the `impeccable` launcher script) lives on GitHub and is pulled fresh each session.

## Setup (once per session)

1. If `/tmp/impeccable` does not exist, run:
   `git clone --depth 1 https://github.com/pbakaus/impeccable /tmp/impeccable`
2. Read `/tmp/impeccable/plugin/skills/impeccable/SKILL.md` in full and follow it.
3. Treat `${CLAUDE_SKILL_DIR}` as `/tmp/impeccable/plugin/skills/impeccable`; every `reference/...` link in it is relative to that folder.
4. Commands it supports include: shape, init, document, extract, critique, audit, polish, bolder, quieter, distill, harden, onboard, animate, colorize, typeset, layout, delight, overdrive, clarify, adapt, optimize, live, generate. With no command given, follow its routing menu.

If its launcher script can't run (it may try to download a binary), follow the skill's own "Launcher unavailable" fallback: read the project's PRODUCT.md / DESIGN.md directly and continue with the reference playbooks. If the clone itself fails, say so plainly.
``````

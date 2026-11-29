---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the ui-ux-pro-max skill instructions"
aliases: []
links: ["[[ui-ux-pro-max]]"]
---
# Ui ux pro max (source backup)

> Verbatim backup of the ui-ux-pro-max skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "ui-ux-pro-max"
description: "UI/UX design intelligence (styles, palettes, font pairings, 130 UX rules, stacks) for designing, building, reviewing or fixing web and app interfaces and design systems."
---

# UI/UX Pro Max (nextlevelbuilder/ui-ux-pro-max-skill)

This is a loader. The real skill (its searchable CSV database, search.py script and reference files) lives on GitHub and is pulled fresh each session, so it always matches the latest upstream version.

## Setup (once per session)

1. If `/tmp/uiux` does not exist, run:
   `git clone --depth 1 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill /tmp/uiux`
2. Read `/tmp/uiux/.claude/skills/ui-ux-pro-max/SKILL.md` in full and follow it.
3. Wherever it says `${CLAUDE_PLUGIN_ROOT}`, use `/tmp/uiux`. So the search tool is:
   `python3 /tmp/uiux/.claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --design-system` (or `--domain <domain>` / `--stack <stack>`).
4. `references/...` paths are relative to `/tmp/uiux/.claude/skills/ui-ux-pro-max/`.

If the clone fails, say so plainly and fall back to general UI/UX best practice, labelled as a fallback rather than a database match.
``````

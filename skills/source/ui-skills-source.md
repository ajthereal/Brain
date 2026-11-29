---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the ui-skills skill instructions"
aliases: []
links: ["[[ui-skills]]"]
---
# Ui skills (source backup)

> Verbatim backup of the ui-skills skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "ui-skills"
description: "Use before UI work to pick the smallest useful UI Skills context (ibelick/ui-skills) via its CLI: accessibility, motion performance, metadata, baseline UI, improve-ui."
---

# UI Skills Root

You are the routing layer for UI Skills (github.com/ibelick/ui-skills).

Use it when there is a clear UI goal. If the goal is unclear, ask one short question.

If the goal is clear, choose the right category, load the smallest useful skill context, then implement.

## Protocol

1. decide if the task is UI-related
2. if not, return `no skill needed`
3. identify the likely category
4. inspect that category with the CLI
5. select the smallest useful skill set
6. load only selected skill(s)
7. implement using that context

## CLI

Run with `npx -y` (npm works in the workspace):

```bash
npx -y ui-skills start
npx -y ui-skills categories
npx -y ui-skills list --category <category>
npx -y ui-skills get <slug>
```

If the CLI fails, fall back to `git clone --depth 1 https://github.com/ibelick/ui-skills /tmp/ui-skills` and read `/tmp/ui-skills/skills/<slug>/SKILL.md` directly (e.g. baseline-ui, fixing-accessibility, fixing-motion-performance, fixing-metadata, improve-ui).

## Selection Rules

Prefer 1 skill.

Use 2 only when the task needs two clear angles.

Use 3 only for broad review, redesign, or multi-surface work.

Never use more than 3.

Route by topic, then stack, then specificity.

Prefer specific skills over broad skills.

Prefer framework-specific skills when the stack is obvious.

For quick cleanup, prefer the most specific craft, visual, or layout skill available.

If unsure, inspect categories and pick the safest narrow skill.
``````

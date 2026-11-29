---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the web-design-guidelines skill instructions"
aliases: []
links: ["[[web-design-guidelines]]"]
---
# Web design guidelines (source backup)

> Verbatim backup of the web-design-guidelines skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "web-design-guidelines"
description: "Review UI code against Vercel's Web Interface Guidelines. Use when asked to review my UI, check accessibility, audit design, review UX, or check a site against best practices."
---

# Web Interface Guidelines (by Vercel)

Review files for compliance with Web Interface Guidelines.

## How It Works

1. Fetch the latest guidelines from the source URL below
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the fetched guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch to retrieve the latest rules (or `curl`, since GitHub is reachable from the workspace). The fetched content contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Fetch guidelines from the source URL above
2. Read the specified files
3. Apply all rules from the fetched guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
``````

---
type: playbook
status: active
updated: 2026-11-29
summary: "Reviews UI code against Vercel's Web Interface Guidelines and reports findings as file:line (installed, third-party)."
aliases: []
links: ["[[ui-build-pipeline]]", "[[web-design-guidelines-source]]"]
---
# Web design guidelines

> Reviews UI code against Vercel's Web Interface Guidelines and reports findings as file:line (installed, third-party).
> Backup of the full instructions: [[web-design-guidelines-source]]

## Now
Triggers on requests to review UI, check accessibility or audit design; step 4 of ui-build-pipeline.

## Detail
- Installed, third-party. Fetches the latest guidelines from the vercel-labs web-interface-guidelines repo before each review.
- Reads no AJ data.
- Related notes: [[ui-build-pipeline]]

## Log
- 2026-11-29 — added

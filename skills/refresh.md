---
type: playbook
status: active
updated: 2026-11-29
summary: "The /refresh command: produces a compact copy-paste handover so AJ can continue in a fresh chat without paying for a long history."
aliases: []
links: ["[[ai-usage-protocol]]", "[[preferences-for-ai]]", "[[refresh-source]]"]
---
# Refresh

> The /refresh command: produces a compact copy-paste handover so AJ can continue in a fresh chat without paying for a long history.
> Backup of the full instructions: [[refresh-source]]

## Now
Triggers when AJ types /refresh or asks for a handover to a new chat. Makes no tool calls, answers in casual Indonesian with one code block and one instruction line.

## Detail
- Output is at most about 250 words and holds only task-specific state, not memory facts. No sensitive data is included.
- Supports his goal of keeping Claude usage efficient.
- Related notes: [[ai-usage-protocol]], [[preferences-for-ai]]

## Log
- 2026-11-29 — added

# AGENTS.md — rules for any AI using this vault

1. Read `00-index.md` first. Open only the notes you need; stop at the summary if it is enough.
2. Get the latest version before writing (pull/refresh), never write from a stale copy.
3. Add, don't overwrite. AJ's own edits always win.
4. Never delete. Move retired notes to `archive/`.
5. After every write update the note's `updated`, its line in `00-index.md`, and `changelog.md` (date, which AI, what changed).
6. One fact, one place. Link with [[note-name]] instead of copying.
7. Numbers and records go to Google Sheets (HQ Data, id 1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0); notes link to them.
8. Write in English; keep Indonesian quotes and scripts verbatim.
9. Open the private vault (`brain-private`) only when needed; never copy private content into this vault or `st-kit`.
10. No names, phone numbers or team figures in `st-kit`.
11. If a write fails, say so plainly; never fail silently.
12. Commit messages look like: `[claude] updated hq: new Today tab`.

## Never include (anywhere)
Passwords, KTP/NIK numbers, full bank or card numbers (last 4 digits are OK), API keys, tokens, OTPs.

## Note format
```
---
type: person | project | topic | playbook | spec | journal
status: active | paused | done | archived
updated: YYYY-MM-DD
summary: One line: what this note is and its current state
aliases: [other names]
links: []
---
# Title

> Summary in 3 lines or fewer

## Now
Current state, decisions, next step

## Detail
Everything else

## Log
- YYYY-MM-DD — dated changes, newest first
```
File names: lowercase-with-dashes, stable.

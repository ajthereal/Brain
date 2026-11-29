---
type: playbook
status: active
updated: 2026-11-29
summary: "Turns AJ's dictated day (who he met, what he did, closings) into HQ Data updates after he approves a short review."
aliases: []
links: ["[[hq]]", "[[crm]]", "[[people-tree]]", "[[hq-journal-source]]"]
---
# Hq journal

> Turns AJ's dictated day (who he met, what he did, closings) into HQ Data updates after he approves a short review.
> Backup of the full instructions: [[hq-journal-source]]

## Now
Triggers when AJ tells Claude about his day in chat: who he met or talked to and the result, what he did, what he thinks, closing or no closing. Claude matches people, shows a review, waits for his OK, then writes. The same flow exists as the HQ Journal artifact.

## Detail
- Reads and writes the HQ Data sheet (id 1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0) through the Google Sheets connector, never the Apps Script URL.
- Tabs: people (stage, last contact, next date and action), touchlog, purchases, tasks, journal. The journal row is always appended last.
- Never overwrites or deletes rows; "What I think" stays in the journal tab only, never in people notes.
- Next follow-up dates are set by stage (for example Prospect +2 days, TRME Active +7, Customer +30).
- Tasks written here show up in HQ Today.
- Related notes: [[hq]], [[crm]], [[people-tree]]

## Log
- 2026-11-29 — added

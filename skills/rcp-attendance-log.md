---
type: playbook
status: active
updated: 2026-11-29
summary: "Logs a meeting attendance list (RCP, MSM or BSE I) as one mtg row in HQ Data teamdata."
aliases: []
links: ["[[hq]]", "[[success-together-team]]", "[[success-together-system]]", "[[lucky-melita]]", "[[jeffrey-nova]]", "[[rcp-attendance-log-source]]"]
---
# Rcp attendance log

> Logs a meeting attendance list (RCP, MSM or BSE I) as one mtg row in HQ Data teamdata.
> Backup of the full instructions: [[rcp-attendance-log-source]]

## Now
Triggers when AJ sends a list of names as attendance for an RCP (or MSM / BSE I) meeting today. Claude replies short and casual in Indonesian: logged, total count, merged pairs.

## Detail
- Appends one row per meeting to the teamdata tab of the HQ Data sheet (id 1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0): type mtg, period = meeting date, scope rcp / msm / bse1, value = attendee count, note = JSON list of names.
- Names are mapped to the uppercase Nu Skin genealogy keys because HQ matches on them; couples sharing one key count as one entry.
- Lucky Melita and Jeffrey Nova are logged only if they are in the list AJ sent.
- Related notes: [[hq]], [[success-together-team]], [[success-together-system]], [[lucky-melita]], [[jeffrey-nova]]

## Log
- 2026-11-29 — added

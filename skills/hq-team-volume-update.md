---
type: playbook
status: active
updated: 2026-11-29
summary: "Refreshes team volume in HQ Data teamdata from the Nu Skin Team Genealogy PDF with no questions asked."
aliases: []
links: ["[[hq]]", "[[success-together-team]]", "[[people-tree]]", "[[hq-team-volume-update-source]]"]
---
# Hq team volume update

> Refreshes team volume in HQ Data teamdata from the Nu Skin Team Genealogy PDF with no questions asked.
> Backup of the full instructions: [[hq-team-volume-update-source]]

## Now
Triggers when AJ sends the Nu Skin Team Genealogy PDF (PT AHU, commission period) or says "update HQ data". Claude just does it and reports in 3 to 5 lines.

## Detail
- Writes to the teamdata tab of the HQ Data sheet (id 1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0): tov rows (org, personal, one row per leg), pv rows per person, and one snap row per PDF line as permanent history.
- Parked people are left untouched; new zero-volume Brand Representatives are mentioned, not added.
- Numbers are stored as text with comma decimals. Team names and volumes stay in the sheet, never in a public repo.
- Uses the Google Sheets connector, never the Apps Script URL.
- Related notes: [[hq]], [[success-together-team]], [[people-tree]]

## Log
- 2026-11-29 — added

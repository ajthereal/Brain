---
type: playbook
status: active
updated: 2026-11-29
summary: "Reads Nu Skin pickup and handover photos and logs each movement as a row in the Nu Skin Stock Log sheet."
aliases: []
links: ["[[stock-tracking]]", "[[hq]]", "[[stock-log-source]]"]
---
# Stock log

> Reads Nu Skin pickup and handover photos and logs each movement as a row in the Nu Skin Stock Log sheet.
> Backup of the full instructions: [[stock-log-source]]

## Now
Triggers when AJ sends Nu Skin pickup or handover photos, or says stock in/out. Replies in 2 to 4 lines with the Entry IDs and what is still waiting for handover.

## Detail
- Writes to the Google Sheet "Nu Skin Stock Log (master)" (id 18ZL4A9UFj0FwvnR4uPqemzCuYcSGx1aDzIc6RnnpM_Y), tab Log; HQ's Stock tab writes to the same sheet, so the format must match.
- Photos go to the Drive folder "Nu Skin Stock Photos" (id 1j3IlplvrCgFPTG1cpXXGKVpvcNWaPvAI) when the Drive tool can upload them.
- IN rows are pickups, OUT rows are handovers that close an IN; rows are only appended, never edited.
- Customer names and invoices are data and never go in a public repo.
- Related notes: [[stock-tracking]], [[hq]]

## Log
- 2026-11-29 — added

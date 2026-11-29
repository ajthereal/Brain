---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the rcp-attendance-log skill instructions"
aliases: []
links: ["[[rcp-attendance-log]]"]
---
# Rcp attendance log (source backup)

> Verbatim backup of the rcp-attendance-log skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "rcp-attendance-log"
description: "Use when AJ sends a list of names as attendance for RCP (or MSM / BSE I) meetings today, to log it in HQ Data teamdata as an mtg row."
---

# RCP attendance log

No need to search for where to record. Attendance always goes to the HQ Data Google Sheet, tab `teamdata`.

## Target
- Spreadsheet id: `1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0` (the larger "HQ Data" in Drive; ignore the second empty one)
- Tab: `teamdata`, columns: type, period, scope, value, note
- Use the Google Sheets connector (load with ToolSearch), not the Apps Script URL.

## Row format
One row per meeting, appended (never overwrite old rows):
- type: `mtg`
- period: the meeting date `yyyy-mm-dd` (today's date in Asia/Jakarta unless AJ says otherwise)
- scope: `rcp` (or `msm` / `bse1` if he says so)
- value: number of attendees, comma decimal as text, e.g. `14,00`
- note: JSON list of attendee names, e.g. `["Lenny", "BONNY ARMEITHA", ...]`

Append with `append_values` on range `teamdata!A1`. It fills the first blank row; that is fine because HQ only reads by type.

## Name mapping (important, HQ matches on these)
Use the uppercase key from the Nu Skin genealogy for people with a key. Keep plain first names for people without one. Look at earlier `mtg` rows in the tab if unsure.
- Damai / Cathy -> `DAMAI PUTRA FITRYAN`
- Nancy -> `NANCY SONDA APRIANY TAMPUBOLON`
- Bonny -> `BONNY ARMEITHA`
- Sifra -> `SIFRA TREISA`
- Yovita -> `YOVITA AMANDA`
- Tien / William -> `TIEN VANNY SETIAWAN`
- Jevon / Lala (Jevon Lala) -> `EMANUELLA TAMARA`
- Jeffrey / Nova (Jeffrey Nova) -> `PT CAHAYA KASIH JAYA`
- Lucky / Melita -> `PT PELITA BERKAT LESTARI`
- Daniel / Evilin -> `DANIEL THOMAS SURYADISASTRA`
- Rizky / Ribka -> `RIZKY DWI PUTRA`
- Diyan / Ayu Dian -> `DIYAN HAPSARI`
- Suwento / Sukman -> `SUWENTO HALIM`
- Others stay as written, e.g. Vania, Lelie, Inggrit, Fiona, Lenny, Michael, Ray, Olla, Adolf, Cipto Ho, Reynie.

Couples or pairs that share one key (Jevon + Lala, Jeffrey + Nova, Damai + Cathy) count as ONE entry.

## Rules
- Lucky Melita and Jeffrey Nova join as Zoom panelists and AJ hosts. Only log them if they are in the list AJ sent; do not add them on your own.
- Do not use the old Monitoring dashboard artifact (retired).
- If a name is new or unclear, log as written and mention it in one line.
- If the sheet write fails, tell AJ plainly why.

## Reply
Short, in Indonesian, casual. Say: logged, total count, and any merged pairs or names left out. No recap of the steps.
``````

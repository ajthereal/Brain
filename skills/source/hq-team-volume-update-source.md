---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the hq-team-volume-update skill instructions"
aliases: []
links: ["[[hq-team-volume-update]]"]
---
# Hq team volume update (source backup)

> Verbatim backup of the hq-team-volume-update skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "hq-team-volume-update"
description: "Use when AJ sends the Nu Skin Team Genealogy PDF (PT AHU, commission period) or says 'update HQ data' to refresh team volume in the HQ Google Sheet."
---

# HQ team volume update

Goal: turn the Genealogy PDF into updated rows in the `teamdata` tab of the HQ Data sheet, fast, with no questions. Do not ask for confirmation; just do it and report.

## Target
- Spreadsheet id: `1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0` (the larger "HQ Data" in Drive; ignore the second empty one)
- Tab: `teamdata`, columns A:E = type, period, scope, value, note
- Use the Google Sheets connector (load with ToolSearch: `select:mcp__Google_Sheets__get_values,mcp__Google_Sheets__update_values`). Never the Apps Script URL.
- Team names and volumes live only in the sheet, never in the public HQ repo.

## Steps (minimal calls)
1. Read the PDF already shown in the conversation. Note commission period (yyyy-mm) and the as-of date = today.
2. ONE read: `teamdata!A1:E400`. Locate rows by content, never by remembered row numbers:
   - the `tov` rows for the PDF's period (org, personal, leg:...)
   - the `pv` rows for the same period
   - the last used row (for appending snap rows)
   - existing `park` rows (parked people are not in the PDF, leave their rows untouched)
3. Compute (verified against Sep and Oct):
   - personal = root (level 0) GSV
   - each leg = that level-1 member's LTSV ("-" counts as 0)
   - org = personal + sum of all level-1 LTSV
   - Check: Oct org 55974,84 = 3004,8 + 33962,04 + 16995 + 2001 + 12
4. Update in place (single `update_values` per contiguous block):
   - `tov` rows: org (note `per <d Mon>`, e.g. `per 8 Nov`), personal, and one `leg:<Name>` row per existing leg. Keep the existing leg names and order. If a level-1 member appears that has no leg row, add one next to the others and say so.
   - `pv` rows: for every person who already has a pv row for this period: value = their GSV, note = `ltsv:<LTSV>|asof:<yyyy-mm-dd>`. Rewrite the whole contiguous pv block in one call, re-sending parked people's rows exactly as they were (old asof stays).
   - New names that are zero-volume Brand Representatives and not in the `mon` tree: do NOT add pv rows, just mention them. Add a pv row only if they have volume or are in the tree.
5. Append history (never skip, AJ wants every dataset kept): one `snap` row per PDF line after the last used row, in one `update_values` call:
   `snap | <as-of yyyy-mm-dd> | <NAME> | <GSV> | {"lvl":n,"title":"...","bblk":n,"ltsv":n,"flex":n}`
   Include every person in the PDF, including untracked BRs. HQ ignores `snap`, so it is safe.
6. Verify with one small read of the tov block and the first snap rows (check values and that nothing overwrote other rows).

## Formats
- Numbers are text with comma decimals: `7709,00`, `20,00`. Note column uses dot decimals inside ltsv (`ltsv:1405`).
- Only types `tov`, `pv`, `cfg`, `mtg`, `park`, `conv`, `lead`, `mon` exist; do not invent other types except `snap`.
- Do not touch `cfg`, `mon`, `mtg`, `conv`, `lead`, `park` rows in this task.

## New period
If the PDF's period has no tov/pv rows yet (new month): create them below the previous month's block using the same scopes and names, then continue as above. Carry over names from the previous month's pv rows except parked people.

## Report back (3 to 5 lines, English)
Org total, each leg, notable movers, new names not added, anything parked untouched. No recap of steps.
``````

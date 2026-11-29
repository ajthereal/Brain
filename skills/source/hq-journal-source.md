---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the hq-journal skill instructions"
aliases: []
links: ["[[hq-journal]]"]
---
# Hq journal (source backup)

> Verbatim backup of the hq-journal skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "hq-journal"
description: "Use when AJ tells Claude about his day (who he met or talked to and the result, what he did, what he thinks, closing and no closing) to log it into HQ Data."
---

# HQ Journal (chat version)

AJ's daily journal turns into HQ updates so he never has to enter people one by one in HQ. The same flow exists as a page: HQ Journal artifact, https://claude.ai/artifact/9LyHEPGTrzF8gvx4FeUpvZ . This skill is the chat version: he dictates or types his day here and Claude does the rest. Keep both behaving the same.

## The four parts of an entry
1. Who I met or talked to, with the result
2. What I did (activities, promises)
3. What I think (private: only goes in the journal tab, never into people notes)
4. Closing and no closing

He writes mixed Indonesian and English, often messy. If a part is missing, don't ask for it; just log what he gave.

## Where it goes
Google Sheet "HQ Data", spreadsheet id `1KgBUiaKvBqOBEz-QFHaAoFfofdjNrH4XthGyaU2dVK0`, through the Google Sheets connector (never the Apps Script URL). Dates are text yyyy-mm-dd, Asia/Jakarta.

- `people` (A:T): id, name, stage, tags, market, phone, lastContact, lastOrder, nextDate, nextAction, hot, notes, verify, trmeStart, sponsor, birthday, email, sentDate, waiting, exposures
- `touchlog` (A:H): id, pid, date, type, result, note, method, interest. One row per person contact. method = "Journal".
- `purchases` (A:G): id, pid, date, product, qty, days, gv. One row per closing.
- `tasks` (A:H): id, t, day, part, dur, ic, c, done. New rows: dur "15m", ic "tasks", c "sand", done "FALSE".
- `journal` (A:I): id, date, met, did, think, closing, summary, changes (JSON), savedAt. One row per saved entry, always appended, never overwritten.

## Steps
1. Read `people!A1:T` and match every person he mentions by name (ignore honorifics like Ko, Ci, Kak, Bu, Pak). Merge mentions of the same person across the four parts. Skip people only mentioned in passing (speakers, family).
2. For each person work out:
   - how: Met, Call, Message or Zoom
   - result: Replied, Meeting set, Thinking, Ordered, No reply, Not now, Attended, Scanned, Presented or Referral (a closing = Ordered)
   - stage change, only when clear. Stages: Namelist, Relationship, Prospect, Closing, TRME Active, Customer, Warming Partner, Partner, Not Now. TRME closing → TRME Active; other product → Customer (unless already TRME Active or Partner); interest, scan or presentation → Prospect if they were Namelist or Relationship; yes to the business → Warming Partner; clearly not interested → Not Now. New people start at Prospect if there was a real product conversation, otherwise Namelist.
   - nextDate: a date he mentions, otherwise by the stage after the update: Closing or Prospect +2 days, Namelist +3, Warming Partner +3, TRME Active +7, Customer +30, Relationship +14, Partner +7, Not Now +60
   - nextAction: short English next step
   - note: one line in his own language, keep numbers like the Prysm score
   - closing product and qty, or the no-closing reason
3. Tasks: anything he promised or must do becomes a task ("besok" = tomorrow, default tomorrow, part morning/afternoon/evening).
4. Show him a short review before writing anything: each person (stage change, result, next follow-up), each task, closings and PSV today (TRME 1000, Duo 1000, RESET 500 per set). If a name matches several people or none, ask which one (or confirm it's someone new). Wait for his OK.
5. Write, in this order, and report each part plainly:
   - existing people: update `people!C{row}:J{row}` (stage, keep tags/market/phone as they are, lastContact = today, lastOrder = today if closing, nextDate, nextAction); set trmeStart (column N) to today on a first TRME closing if empty
   - new people: append to `people` with id = name slug (unique), tags "journal", lastContact today
   - append touchlog rows, purchases rows, task rows
   - append the journal row last, always, even if there were no people
6. If any write fails, say exactly which part failed and why in plain words, and don't repeat the parts that already saved (they would be added twice).

## Rules
- Never overwrite a tab or delete rows; HQ's history matters to him.
- Never put "What I think" into people notes or touchlog.
- Use the tasks tab for anything that should show up in HQ Today.
- Keep replies short; he reads on his phone.
``````

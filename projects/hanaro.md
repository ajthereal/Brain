---
type: project
status: active
updated: 2026-12-13
summary: Family money app (repo Hanaro): expense, bank balance and credit-card tracking, replacing YNAB. Design and product decisions only.
aliases: [budget app, Hanaro, YNAB clone]
links: ["[[hq]]"]
---
# Hanaro (money app)

> Family money app (repo Hanaro): expense, bank balance and credit-card tracking, replacing YNAB. Design and product decisions only.

## Now
10 Dec 2026: actively being worked on again (push alerts, per-card labels, one Apps Script project). Scope is the 14 Nov direction: expenses, bank balances, card usage and limits. Aim to cancel YNAB before its 6 Jan 2027 renewal. Money specifics are in the private vault.

## Detail
Financial specifics (balances, loans, household needs) live in the private vault note personal-finance (private vault).

- Origin: wanted a YNAB/Monarch-style budgeting app with Indonesian bank import (BCA, Jenius), built from iPad/iPhone, cloud-based. Pain: YNAB monthly assignment, not features. Wife uses it too; app must be simple enough for both. Both stopped using YNAB budget/assign in practice; he stopped YNAB and paused the nightly YNAB check (14 Nov 2026).
- Nov 2026 decision: replace YNAB with own system, a separate home-screen web app (not inside HQ) on both iPhones; name "Hanaro" (Korean "as one"; "Dompet" rejected); plain github.io address OK; repo "Hanaro"; polish bar: equal or better than YNAB, Monarch, Rocket Money. Planning in Opus, coding by Sonnet.
- Look: soft pastel card style with big numbers and floating nav bar; colors from wife's favorite characters (Hangyodon, Scrump: mint/teal/sky blue, pink, yellow) plus red octopus accent. Dark plain mockup was ugly.
- 14 Nov direction (supersedes earlier broader scope): expense tracking, bank balances, credit card usage and limits; must be snappy so both keep logging. Categories copy YNAB exactly (7 years), plus a big Business category with small categories under it.
- Receipts: every receipt photo goes to the existing PT receipt _inbox folder in Drive (unchanged), no billable question; a separate PT finance app will consume them. PT-filed expense still counts as family spending too; no judging deductibility.
- UX: YNAB-style Add screen with calculator keypad (slides away on scroll, returns on amount tap), category picker (Suggested, Pinned, grouped, search), GPS-predicted payee/category, instant appearance of wife's entries, bank-email confirmation as failsafe; unpaid card charges grouped with one end-of-day reminder; payee list; cached data shown instantly with background refresh; Home shows what they spend each day (not "Safe to spend per day"), excluding PT/business accounts; foreign-currency expenses must work normally overseas; held pass-through money (convention tickets, customer orders) tracked separately and extendable; separate web/desktop dashboard for monthly/yearly planning in the same design language; YNAB history import for continuity and payee suggestions.
- 15 Nov budget decisions: tabs Home, Budget, Spending, Activity, Account; Home shows left to spend this month plus per category; budget per YNAB category with rollover; fill order follows Ramsey Solutions with debt snowball; PT -> personal transfer is budget income; KUR stays outside the budget.
- 1 Dec: AJ isn't using Hanaro (most expenses arrive automatically from bank emails) and says the real issue is not the app; Hanaro is parked for now.
- 7 Dec: new-charge alerts move from Telegram to push notifications that open Hanaro straight to entering that transaction, plus a notification history in Hanaro; pushes go to AJ's phone only.
- 10 Dec: actively working on Hanaro again; every transaction and push is auto-labelled with whose card it was (AJ or wife).
- 10 Dec: back end merged into one Apps Script project with one pasted file (replaces "Hanaro API" and "Hanaro Gmail Capture"), no redundant code.

## Log
- 2026-12-13 — weekly memory sync: active again, push alerts, card labels, single Apps Script (supersedes 1 Dec "parked")
- 2026-12-06 — weekly memory sync: Hanaro parked
- 2026-11-15 — Budget structure decisions.
- 2026-11-14 — New direction; YNAB paused.
- 2026-11 — Name Hanaro chosen; replace YNAB decision.

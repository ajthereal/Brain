---
type: spec
status: active
updated: 2026-12-27
summary: Where AJ's CRM lives (HQ Data people tab / HQ) and its rules; the old Success Together CRM artifact is retired.
aliases: [Success Together CRM, HQ people tab, Business Operating System, OPP Tracker]
links: ["[[quiz-leads]]", "[[hq]]", "[[success-together-team]]"]
---
# CRM (HQ people tab)

> Where AJ's CRM lives (HQ Data people tab / HQ) and its rules; the old Success Together CRM artifact is retired.

## Now
HQ is the master CRM. Details of the app are in [[hq]]; lead routing in [[quiz-leads]].

## Detail
- The CRM is the "people" tab of the HQ Data Google Sheet; the old Success Together CRM artifact and Sheets/ChatGPT databases are retired (Success Together CRM no longer used as of 2 Nov 2026).
- CRM only holds people who registered under AJ's name; people under other coaches stay out (their business; AJ only keeps their data).
- History: he wanted one master CRM ("one truth") covering leads, customers and customers activated as business partners, with Claude as hands-on agent (follow-ups, retention, promotions, pending closings) in a warm tone; a Claude artifact CRM was chosen first (Oct 2026), then superseded by HQ people. Vania's shared namelist excluded.
- He dislikes updating CRM himself: tells Claude (or logs via the journal skill) and only browses the page.
- People stages: Namelist, Relationship, Prospect, Closing, TRME Active, Customer, Warming Partner, Partner, Not Now ([[hq]]).
- OPP Tracker (abandoned fresh-start attempt) and Team Monitoring Sheets (MAXIFS momentum tracking) were earlier Sheets tools; broader Business Operating System sheets (Dashboard, CRM, Weekly Scoreboard, Customer Tracker, Content Planner) and an Excel productivity workbook also existed. Current stack: Claude for thinking, Google Sheets as control center, Apps Script as integration layer.
- PT expenses: Telegram bot (Apps Script) retired Oct 2026; receipts now go to Claude, filed in Drive PT_Receipts with a PT accounting sheet (details in the private vault when needed).
- Wants a business dashboard of current coaching clients, leads funnel and closings.
- 18 Dec 2026: wants "the BEST CRM app" as a standalone app still connected to HQ People ("People is my relationship manager for everyone"). Asked for CRM research first, then said "just build it" with no mockup redraw; repo ajthereal/crm, served at /crm; work lives in a Duet channel.
- Funnel shows this month's results, not all past closes; past customers go in a maintenance view to spot potential VIP repeat-order customers. Monthly goal is 10,000 GSV, not a number of closes.
- Any Apps Script change for this work (including the HQ Funnel widget fix) must arrive in one paste together with the finished CRM app, never midway.
- 22 Dec 2026: the standalone CRM app is named "Closer" (repo ajthereal/crm), with an icon whose big front circle is orange.
- 22 Dec 2026: people who say no or aren't a fit go back into the pool and are contacted again only after a set time (1, 2 or 3 months); old Not Now people come back spread over Jan to Mar 2027. The Funnel iPhone widget connects to Closer.
- 22 Dec 2026: asked for an agency-style redesign proposal; may like the "Distance" concept (one person at a time, others further back) but feels the design needs reworking.
- 22 Dec 2026: the CRM day has two phases: doing (he contacts everyone, the app records who) and reflection (Claude asks him one by one about the people he contacted, ideally by voice like Duet's voice mode) so information isn't lost when he forgets to update.

## Log
- 2026-12-27 — Closer name, pool-return rule, two-phase day
- 2026-12-20 — weekly memory sync: standalone CRM app (/crm) decisions
- 2026-11-07 — Merged crm-and-quiz-leads and crm-quiz-leads.
- 2026-11-02 — Success Together CRM retired.
- 2026-11-01 — business-operating-system folded in.

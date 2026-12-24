---
type: project
status: active
updated: 2026-12-24
summary: AJ's pending setup checklist (Apps Script updates); tick off only when verified done.
aliases: [setup checklist, pending setup]
links: ["[[hq]]"]
---
# Setup checklist

> Reminder list of setup tasks AJ still has to do. Remove an item only when it is verified done, never on assumption.

## Open (as of 5 Dec 2026)
- AJHQ notify: delete the line starting `if (!opts.urgent && hqpQuiet_())` and save (no redeploy) so notifications send at night.
- AJHQ: test a same-day Genealogy PDF re-upload.
- AJHQ: library-sync file, syncbooks line in doPost and a new deployment for Library "Sync books" (may already be done; verify).
- 24 Dec, Hanaro 4.1: AJ pasted 4.0 on 23 Dec; now paste "Hanaro Apps Script 4.1.txt" (sent in chat) over the one file of the Hanaro project, then Deploy, Manage deployments, Edit, New version, Deploy. No need to run `setup`. Verify: after the next hourly run, recent transfers in the Transactions tab carry the flag `card5`.
- 24 Dec, Abba: paste "Abba Apps Script.txt" (sent in chat; same as apps-script/Code.gs in repo abba) over Code.gs of the Abba project, then Deploy, Manage deployments, Edit, New version, Deploy. Verify: Abba shows "Corrected N verses to the exact Bible text", and verse rows in the Abba Data sheet have `checked` in the last column.
- 10 Dec, Hanaro: merged Apps Script deployed and capture sync running; still verify the first card charge shows as a "charge" row in Sheet tab Notifs and the 21:00 evening row appears.
- 8 Dec, AJHQ: add new file "jfam" (jfam.txt) and the jfappend line in doPost below the syncbooks line, then New version deploy (verify: JFam no longer shows "Old save method").
- 24 Dec, AJHQ: replace the file "jfam" with the new jfam.gs and add its two lines (doGet, doPost), then New version deploy (verify: JFam > Family no longer says "This phone still uses the HQ code"). The 8 Dec jfam item above looks done: the Sheet has had only appended JFam rows since 8 Dec.
- 5 Dec note still open for the notify quiet-hours line.

## Log
- 2026-12-24 — [claude] JFam own-key paste added.
- 2026-12-24 — Abba script paste added.
- 2026-12-24 — Hanaro 4.0 pasted by AJ; replaced by the 4.1 paste.
- 2026-12-23 — Hanaro v4 paste added.
- 2026-12-13 — weekly memory sync: Hanaro and JFam items
- 2026-12-06 — Note created by weekly memory sync.

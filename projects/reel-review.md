---
type: project
status: active
updated: 2026-12-06
summary: claude.ai artifact where AJ circles frames and writes notes on draft video cuts.
aliases: [Reel Review, review notes]
links: ["[[video-editing-skills]]", "[[reels]]"]
---
# Reel Review page

> claude.ai artifact where AJ circles frames and writes notes on draft video cuts.

## Now
Built 25 Nov 2026 by a Sonnet agent, checked by a fresh-context reviewer. Say "check my review notes" to read them.

## Detail
- Inspired by Final Phase Lite's "circle and describe" edits; iPad/iPhone page.
- Artifact slug 2d7315ed-cb1f-4bb7-96f0-770c19285990. Files: index.html, drafts.json (id, title, version, file, fps, date, note), drafts/<id>.mp4 (proxy up to 32 MB, e.g. 720p). Add a draft: publish_files patch with the mp4 plus updated drafts.json.
- Notes live in the artifact db collection "notes" (draft, version, t, tc, text, kind, box/path normalized 0..1, img asset id at /_blob/<id>, status open/done); read with db_query where draft == id.
- 2 Dec: draft list should be organised per project: pick project, then video, then version.

## Log
- 2026-12-06 — weekly memory sync: per-project drafts
- 2026-11-25 — Built.

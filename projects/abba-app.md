---
type: project
status: active
updated: 2026-12-24
summary: Abba, a private prayer journal app (repo abba): he writes, Claude Haiku picks Bible verses, and answered prayers become stones. Stones redesign live since 24 Dec 2026.
aliases: [Abba, curhat app, prayer journal]
links: ["[[faith]]"]
---
# Abba app

> Abba, a private prayer journal app (repo abba): he writes, Claude Haiku picks Bible verses, and answered prayers become stones. Stones redesign live since 24 Dec 2026.

## Now
"Stones" redesign live on main since 24 Dec 2026 (chosen over "Sky"; replaces the quiet journal look). Three views: Talk, Praying, Remember. Talk must look like a chat (AJ's rule): his entries in bubbles on the right, verses on the left. Every answered prayer and win becomes a stone on a pile, after Samuel's Eben-Haezer (1 Samuel 7:12).
Waiting on AJ: paste the new Apps Script once (see [[setup-checklist]]). The app works without it, but exact verses, edit, delete and the device list need it.

## Detail
- A simple app to "curhat" with God: unload burdens and keep a diary to look back on; chat-app look, mostly white and calming; sections for prayer list, answered prayers, big and small wins (wins and answered prayers mostly auto-detected).
- Name picked from Selah / Ebenezer / Abba. App lives on GitHub (repo abba); messages stored in a new private Google Sheet in his Drive.
- Replies never speak as if God is answering, only fitting Bible verses that strengthen, in the language he writes in (Indonesian TB or English). Automatic, via Claude Haiku API (chosen over Gemini free tier).
- Verse text is looked up, never taken from the AI: TB from SABDA (bolls.life as backup), English from bible-api.com. If the lookup fails, only the reference shows. Psalm numbers follow printed TB. Reason: the 24 Dec audit found 12 of 14 Indonesian verses misquoted.
- Drafts, unsent entries and a small cache are kept on the device, encrypted, and open with Face ID; the app opens and takes writing offline.
- Fully private (only him), Face ID lock, photo attachments when needed, no reminders. Must work on iPhone, iPad and desktop layouts.

## Log
- 2026-12-24 — Talk changed to chat bubbles, live.
- 2026-12-24 — Audit, Stones redesign and fixes pushed live; new Apps Script sent to AJ in chat.
- 2026-12-13 — Note created by weekly memory sync.

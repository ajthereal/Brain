---
type: project
status: active
updated: 2026-12-13
summary: Web app (repo ajthereal/worship) for AJ's church pelayanan: set lists, lead sheets, practice. Data in HQ Data.
aliases: [Worship, contekan app]
links: ["[[worship-pelayanan]]", "[[hq]]", "[[songwriter-app]]"]
---
# Worship app

> Web app (repo ajthereal/worship) for AJ's church pelayanan: set lists, lead sheets, practice. Data in HQ Data.

## Now
19 Nov 2026: approved redesign mockup, "build it"; Claude is the song analyser, app only displays and corrects. Proof song: Allah Sanggup.

## Detail
- Cheat-sheet playlist per service plus easier transcribing and learning; pasted or screenshot WhatsApp set lists ("Title (singer) E/F").
- iPad on the keyboard stand; YouTube loop + slow down; audio key/BPM/chord detection wanted; MIDI-in support (mini controller).
- Live at ajthereal.github.io/worship; repo created by AJ; data in HQ Data tabs wsongs and wsets ([[hq]]).
- First build design disliked; wants elegant, functional, fast UI. Four modes built at once: transcribe, practice (slow/loop), listening mode, live performance (lead sheet, setlist, notes). Light and dark fine.
- He downloads each song's mp3 and adds it via Google Drive (one per song; syncs across devices). Wants real pitched notes on the staff (tuttis), real lead-sheet notation, not one-chord-per-bar.
- Evening 19 Nov: in-browser chord detection not good enough; wants Moises-level analysis; decision: Claude generates the draft lead sheet from the mp3; app lets him fix bars/beats in the grid.
- Planning reviewed by fresh-context reviewers; all coding by Sonnet.
- 11 Dec: wants chord charts found automatically (Ultimate Guitar or other worship sites) when he adds a set; simple verse/chorus charts are fine. A Sonnet scheduled task does it now, an in-app "Find chords" button later.

## Log
- 2026-12-13 — weekly memory sync: automatic chord charts
- 2026-11-19 — Redesign approved; Claude-as-analyser decision.

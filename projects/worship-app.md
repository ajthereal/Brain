---
type: project
status: active
updated: 2026-12-27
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
- 24 Dec 2026: asked for an audit and redesign (mockup first): he can't transcribe fast or use it easily for the service; rehearsal is on the day itself so he must learn songs fast. WL lists also come as "1. [Singer] Title (E/F)" with a YouTube link under each song. Approved the "Ready by Sunday" mockup, "build", with chart source labels and the automatic chord finder task turned back on.
- 24 Dec 2026: slowly building a song library, starting with photos of the printed concert book "Worship Legacy - A Symphony of Faith".
- 27 Dec 2026: he sends song audio, Claude analyses it into a lead sheet (sections, PLAY 2X blocks, hits, cues, numbers or letters) with a play-along view (running marker, loops, slow-down, click/chords mixes, flags). Wants that view built into the app (iPad landscape, chart alongside, usable on stage). Skill: worship-song-sheet.
- 27 Dec 2026: no more PDF charts; number charts use Roman numerals like a Real Book, minor chords as small numerals (vi, not VIm). Live mode is manual (tap or foot pedal to advance); running marker is for practice. Unsure about live tap-tempo (drift if the drummer is off). Changing a song's key offline is crucial, and he wants to set beforehand where the modulation happens.

## Log
- 2026-12-27 — 24-27 Dec: redesign, play-along view, Roman numeral charts
- 2026-12-13 — weekly memory sync: automatic chord charts
- 2026-11-19 — Redesign approved; Claude-as-analyser decision.

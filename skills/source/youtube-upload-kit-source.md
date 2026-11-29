---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the youtube-upload-kit skill instructions"
aliases: []
links: ["[[youtube-upload-kit]]"]
---
# Youtube upload kit (source backup)

> Verbatim backup of the youtube-upload-kit skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "youtube-upload-kit"
description: "Prepare everything AJ needs to upload a new YouTube video: titles, description with chapters and sources, tags, thumbnails at upload size, Indonesian SRT subtitles, pinned comment, settings and a 48-hour checklist."
---

# YouTube upload kit (AJ)

Run this after every finished edit from the youtube-editor skill (or when AJ says a video is ready to upload). Output: one Claude Doc per video, titled "YouTube Upload · <video name>", with copy-paste blocks, plus the files sent with SendUserFile. AJ uploads from iPhone and iPad only; anything the YouTube app cannot do goes through studio.youtube.com in iPad Safari with "Request Desktop Website" (watermark, subtitles, keywords, Test & compare).

Replies to him: short, Indonesian/English mix, one line pointing to the doc and the files. Everything written in his voice (description, pinned comment, community text) goes through aj-voice-check first.

## Channel constants (do not re-ask)

| Item | Value |
| --- | --- |
| Channel | AJ Jonathan, handle @ajjonathanong (fallback @coachajjonathan if he says it was taken) |
| Main CTA link | https://alvacy.com/aj (body-age test, credits leads to AJ) |
| Other links | https://alvacy.com/tools, Instagram and Threads @ajjonathanong |
| Playlist | "Fat Loss Pake Science" (create others only when a new series starts) |
| Category / language | Education / Indonesian |
| Audience | Not made for kids. Altered content: No. Paid promotion: tick only if the video promotes a product |
| Disclosure line | "Distributor Nu Skin Resmi. Konten ini edukasi, bukan pengganti saran dokter." Product name always ageLOC® TRME®. No MLM jargon, no income or cure claims |
| Hashtags | 3 max, e.g. #fatloss #turunberatbadan plus one topic tag |

The channel launch kit (banner, avatar, watermark, About text) lives in the doc "YouTube Launch Kit · AJ Jonathan" (https://claude.ai/artifact/UKaRcYfP1hJ9wygbqTwuMm). Read it if a channel-level question comes up.

## Inputs

From the edit session (youtube-editor workdir): `final.mp4`, `work3/transcript.json`, `cues.json` (event times), `gfx/thumb_A.png`, `gfx/thumb_C.png`, the script, and the sources cited on the cards. If they are gone (new session), ask AJ only for what cannot be rebuilt; the transcript can be redone by running youtube-editor's prep and transcribe steps on the final video.

## Steps

1. **Chapters.** Take the chapter-card times from the render log or cues (a chapter starts at its card), floor to whole seconds, format m:ss. First line must be 0:00 (the hook). YouTube needs at least 3 chapters, each at least 10 s. Add a last chapter at the CTA ("Cek body age gratis"). Name them like the chapter cards, short.
2. **Titles.** Write 3 options, under 60 characters, Indonesian, with a specific number or a surprising claim from the video. Do not repeat the thumbnail text word for word. Recommend one and say why in a line.
3. **Description** (copy block, in this order): 2-sentence hook that says what the viewer gets; the CTA line + https://alvacy.com/aj; chapters; "Sumber" with full citations and working links; one line about AJ (coach fat loss, turun 18 kilo dalam 90 hari bareng istri) + the disclosure line; tools link and socials; hashtags.
4. **Sources.** Every link in the description must be opened with WebFetch before it goes in. If an exact URL (PubMed ID, DOI) cannot be confirmed, use a search link that is sure to land on it (e.g. https://pubmed.ncbi.nlm.nih.gov/?term=Author+key+words) rather than a guessed ID.
5. **Tags.** One copy block, comma separated, under 500 characters: the main search phrases first (how Indonesians would search the topic), then broader ones (fat loss, turun berat badan, metabolisme, body age), then AJ Jonathan.
6. **Thumbnails.** Convert both to upload size: 1280x720 JPG, quality 90, under 2 MB.
   ```bash
   python3 -c "from PIL import Image; [Image.open(f'gfx/{n}.png').convert('RGB').resize((1280,720),Image.LANCZOS).save(f'upload/{n}.jpg',quality=90) for n in ['thumb_A','thumb_C']]"
   ```
   Default thumb_A; tell him to use Test & compare with both when Studio offers it.
7. **Subtitles (SRT).** Build from `work3/transcript.json` with the script below. Then read every cue and fix Whisper errors by hand against the script (garbled words, "(suara" noise, stray "ya," or "nih"); keep his slang as spoken. Captions must skip the bumper (no cue between bumper start and end) and must include the full sign-off. Also write `transcript_id.txt` (cue text only) as a fallback for Studio's auto-sync.
8. **Pinned comment.** Lead with the CTA (alvacy.com/aj), then one honest personal line and a question that invites a reply. No rhetorical question right before the CTA.
9. **Settings table** for the doc: thumbnail, playlist, audience, altered content, paid promotion, category, language, subtitles file, end screen (Subscribe + Video "Best for viewer" during the 7 s logo end card, left and right of the logo), visibility (Public; after 3 to 4 videos use Analytics > Audience > "When your viewers are on YouTube").
10. **Shorts plan.** Pick 2 or 3 moments from the transcript (a fact card, a myth, a quick tip), 30 to 60 s each, with their times, to cut with the reels-editor skill. Each Short gets "Related video" pointing to the long video.
11. **48-hour checklist** (as `- [ ]` tasks): share to IG Story with link sticker, Threads, WhatsApp status (groups only if on topic); reply to every comment in the first hour; post the Shorts; after 48 h check CTR and retention in Studio > Analytics (CTR under about 4%: swap to thumb_C; many leaving in the first 30 s: tell Claude so the next hook is stronger).
12. **Doc.** Create "YouTube Upload · <video name>" with sections: Upload steps (numbered, what goes where, file names), Title, Description, Tags, Settings, Pinned comment, Shorts, 48 jam pertama. Send `final.mp4` (attach), both thumbnail JPGs (render) and the SRT (attach) with SendUserFile.

## SRT builder

```python
# python3 srt.py work3/transcript.json upload/captions_id.srt BUMPER_START BUMPER_END
import json, re, sys
src, out, b0, b1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
w = [x for x in json.load(open(src))['words'] if not x[0].startswith('(')]
cues, cur = [], []
for i, x in enumerate(w):
    cur.append(x)
    if (re.search(r'[.?!,]$', x[0]) and len(cur) >= 3) or len(cur) >= 8 or i == len(w) - 1:
        cues.append(cur); cur = []
def ts(t):
    return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{t%60:06.3f}'.replace('.', ',')
rows, prev = [], 0.0
for k, c in enumerate(cues):
    s, e = max(c[0][1], prev), c[-1][2] + 0.15
    if k + 1 < len(cues): e = min(e, max(cues[k + 1][0][1], s + 0.8))
    if k == 0: s = 0.0
    if b0 <= s < b1: s = b1 + 0.1          # nothing over the bumper
    e = max(e, s + 0.8)
    rows.append((s, e, ' '.join(x[0] for x in c))); prev = e
rows[-1] = (rows[-1][0], max(rows[-1][1], rows[-1][0] + 2.5), rows[-1][2])
open(out, 'w').write('\n'.join(f'{i+1}\n{ts(s)} --> {ts(e)}\n{t}\n' for i, (s, e, t) in enumerate(rows)))
print(len(rows), 'cues')
```

After running it, print the cues with times, fix the text, and look again around the bumper and the last cue.

## Check before handing over

- Chapters start at 0:00, at least 3, at least 10 s apart, and match the cards in the video.
- Every URL in the description was opened. alvacy.com/aj is the CTA link everywhere.
- Thumbnails are 1280x720 and under 2 MB.
- SRT has no cue during the bumper and ends with the full sign-off.
- Copy passed aj-voice-check; disclosure line present; ageLOC® TRME® styled right if mentioned.
``````

---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the breakdown-editor skill instructions"
aliases: []
links: ["[[breakdown-editor]]"]
---
# Breakdown editor (source backup)

> Verbatim backup of the breakdown-editor skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "breakdown-editor"
description: "Edit AJ's videos in the Breakdown style (dark documentary explainer: receipts, chapter questions, kicker headlines, data bars) for 16:9 YouTube and 9:16 Reels/Shorts. Use when he asks for Breakdown, documentary, explainer or Raymond Chin style."
---

# Breakdown editor (AJ, 16:9 YouTube + 9:16 Reels/Shorts)

A documentary-explainer style taken from a Raymond Chin long-form breakdown (Nov 2026, 12 min, Indonesian politics). It shows proof on screen, every section asks a question, and his opinions are labeled as opinions. Use it for myth-busting, "the truth about X" and science explainers (fat loss myths, a study, a trend, a product claim). For story/testimonial reels keep reels-editor Style A; for the approved light YouTube look keep youtube-editor. Same footage can go out in both formats: 16:9 for YouTube and a 9:16 crop with captions for Reels/Shorts.

AJ does no setup and records only. Keep replies short, in his Indonesian/English mix: what you made, length, what to check.

## What the reference does (and why it works)

Measured on the reference: 12:19 long, a visual change about every 2 to 3 s in the first 3 minutes, slowing to every 5 to 6 s later. No silence gaps at all (jump cuts everywhere). One continuous music bed. Final loudness -15.5 LUFS with a narrow 4.6 LU range, so it is loud and steady on a phone.

1. **Cold open = the claim plus the stakes in 5 s.** The first frame already has a big two-tone caption (white line plus a coloured italic line), then a quick icon animation, then the primary source (the subject's own clip) by 13 s. No "halo guys" before the hook.
2. **Receipts for every fact.** News screenshots with a yellow highlighter over the key phrase and the date. Quotes on dark backgrounds with a white box behind the key words. Source and date always visible. This is the trust engine of the style.
3. **Chapters are questions.** Torn-paper note with a paperclip on a dark desk, "CHAPTER 0X" in red, the question typed out with a blinking cursor. Each one reopens curiosity (an open loop) and doubles as a YouTube chapter.
4. **Kicker + headline captions, not full subtitles.** A small red label box sets the frame ("MENURUT KEYAKINAN SAYA", "KENAPA MEMILIH RESIGN?") and a big bold caps line delivers the punch. Words light up grey to white as he says them. Only key lines get one, about every 15 to 25 s.
5. **Opinion is labeled.** "Menurut keyakinan saya", "menurut opini gue", "bukan kata-kata gue, banyak pengamat...". Fact vs opinion is visible, so the viewer trusts the facts more.
6. **Data made simple.** Horizontal bars with one highlighted bar and the number counting up (321 vs 157). Simple icon diagrams (scale, chess, nodes lighting up in a row).
7. **Two-camera feel.** Wide and close framings alternate at the jump cuts, so cuts look deliberate.
8. **Look.** Dark, warm practical lights, desaturated, vignette, grain and dust on graphics. Archival photos go black and white. Picture-in-picture photos float beside his head.
9. **Pop-culture beat.** One quick meme-like cutaway (GTA 6) to break the tension.
10. **Ending.** He reflects on the bigger point, asks "menurut kalian gimana?", then a subscribe end card with socials.

Do not copy: political topics, profanity, real people's photos without rights, 2-second cuts for 12 minutes (that needs an asset budget AJ does not have), long full-screen stretches (AJ dislikes being covered, see rules).

## AJ's version (rules)

- **Palette**: charcoal backdrop #101114 with dust and thin HUD corner marks; kicker boxes AJ orange #F97316; accent words peach #FFB078; highlighter yellow #FFE45C; paper #EDE9E0. Fonts: Archivo (heavy, slightly condensed caps for headlines and captions), Zilla Slab Bold (chapter typewriter), Newsreader (article and quote text), DM Mono (labels, sources), Jost and Playfair Italic only on the end card (his existing brand card).
- **Frame 0 shows the hook headline** (no blank first frame; the IG grid uses it).
- **AJ dislikes long covers**: a full-screen card (chapter, receipt, bars, steps, versus, cutaway) lasts 2.4 to 5 s, and there are at least 3 s of his face between two full-screen cards. Prefer a headline or a PiP over his face when a fact can be said in five words.
- **Every receipt is real.** Check each study or article with web search; put the journal or outlet, year and citation on the card. Quote at most a short title; the body line is your own short summary and starts with "Ringkasan:" unless it is a short exact quote. Never invent an article screenshot or a quote.
- **Opinion labels in his voice**: kickers like "Menurut aku", "Pengalaman aku", "Yang aku lihat di klien". Fact cards carry sources; opinion lines carry these labels.
- **Copy rules**: Indonesian/English mix with the English terms he uses (body age, fat loss, lean mass). No MLM jargon, no income or cure claims ("dikenal membantu", not "terbukti menyembuhkan"). In public copy he is "Distributor Nu Skin Resmi", product written ageLOC® TRME®, team #transformwithST first. Run aj-voice-check on every headline, chapter and the caption. No colon setups in headlines ("Yang bikin beda: ..."): split into kicker + headline instead.
- **No sound effects** (he rejected them). Music bed only.
- **Captions**: 9:16 always has running captions (bold caps, 3 words, current word peach, fixed y 0.70; headlines replace them while showing). 16:9 has no burned-in captions (YouTube CC), only headlines.
- **End card**: logo, then @ajjonathanong, then "your fat loss coach" (always, his rule). 16:9 adds an orange SUBSCRIBE label.

## Script shape that makes this style work

When he asks for a Breakdown script (teleprompter, `[ direction ]` lines, aku/kamu, his slang):
1. Cold open (0 to 10 s): the common belief, then the twist. "Kamu pikir X. Ternyata Y." His proof line ("aku udah turun 18 kilo") if relevant.
2. Intro line "Halo, aku AJ, your fat loss coach" after the hook.
3. 3 to 5 chapters, each a question the viewer actually has. Each chapter: claim, receipt (study/article), what it means for you, his opinion, labeled.
4. One data moment per chapter (two numbers to compare is enough).
5. One light pop-culture or daily-life comparison (nasi padang, ojol, GoFood) per video.
6. Close: the bigger point, "menurut kamu gimana? tulis di komen", CTA to the free body age link, sign-off "Sampe ketemu di video berikutnya. Bye bye, my name is AJ, your fat loss coach."
Mark in the `[ direction ]` lines where receipts and data go, so the B-roll list is ready.

## Picture sourcing (free first)

Claude sources every `pip`, `cutaway`, `versus` and backdrop picture itself and never asks AJ for photos. His Canva AI quota is almost used up, so fill each beat in this order and stop at the first step that covers it. A headline, bars or fewer pictures beat spending anything. Receipts stay real screenshots of the real source; never generate a receipt or a real person's face.

1. **Drive library (free).** Reels Assets > B-roll > Backgrounds `1cKaZXf5pS5i1CYUnPYSDxB1Fv2ZzlB0E` and Personal `1xVjHS0y6ci509JnhWLKLRoDete-4gQQX` (random filenames: look at each). Real story beats use his Personal photos.
2. **Unsplash (free, connector).** `mcp__Unsplash__search_photos`, short English query, `plus: "none"` (never Unsplash+), `orientation` landscape for 16:9, portrait for 9:16. Look, pick, `mcp__Unsplash__download_asset` with the `id`, then `curl -sSL -o <path>.jpg "<url>&w=1920"`. Needs `images.unsplash.com` and `unsplash.com` in allowed domains and a confirmed Unsplash email; if blocked, say so in one line and go to step 3.
3. **invideo stock.** Only when `mcp__invideo_Editor__current_user` shows `credits_remaining` > 0 (searching is free, placing costs a little): `new_project`, `register`, `search_library` (`stock_image` / `stock_video`), `add_media`, `export`, `read` the card, curl the file once. Stock video works as a `cutaway` `video`. With 0 credits skip (Nov 2026: 0).
4. **Canva AI (last resort, max 2 images per video).** Only when nothing above covers it: `mcp__Canva__generate-image` (realistic photo, no text, logos or real people's faces; `LANDSCAPE_16_9` or `PORTRAIT_9_16`), poll `get-generate-image-job`, then `create-design` with the media id as `references` (one photo per page, full-bleed) and `export-design` as jpg for the full-size file (the generate result is only a preview). If the quota is used up or it fails, say so in one line, use a headline or bars for that beat and carry on.

Never use random web images. After the video, upload each new image to Drive B-roll > Backgrounds named by what it shows, and say in the delivery line where the pictures came from.

## Workflow

1. **Footage**: Drive "Reels Assets" > Projects > <video name> (Projects folder id `1qNE8fqAlB563mmzzDwCbsnDkOBab6DRM`). Search with `'<folder id>' in ancestors and mimeType contains 'video/'`. Files are 300 to 600 MB: download with the temp-copy method below. If the folder is empty the upload is still running; say so.
2. **Setup** (once per session), **prep**, **transcribe** with the script if he has one (Notion Content Masterplan > Pipeline).
3. **Clean retakes** (long-form): follow youtube-editor "Cleaning retakes" (keep the last clean take, confirm cut points by RMS, never drop the sign-off).
4. **Research the receipts**: web search every fact; note outlet/journal, year, citation, date.
5. **Write cues.json** (below). Read the printed transcript with timings: `python3 -c "import json;w=json.load(open('work/transcript.json'))['words'];print(' '.join(f'{x[0]}@{x[1]:.1f}' for x in w))"`.
6. **Stills first**: `python3 breakdown.py still work cues.json T s.png` at the hook, each headline, each card; look at them in a grid before the full render.
7. **Render** in the background (about 3x real time for 1080p on 2 CPUs; a 10-minute video takes about 30 min): `nohup python3 breakdown.py render work cues.json out.mp4 > r.log 2>&1 &`.
8. **Finish** (end card + music): `python3 breakdown.py finish out.mp4 final.mp4 --music music.mp3 --music-ss 20.5 --logo logo_white.png`.
9. **Verify** (below), then **deliver** with SendUserFile (mp4 as attach). Offer the title, description with chapter timestamps and sources, in one line (or use youtube-upload-kit).

Task list for long videos: prep, receipts, cues + stills, render, finish, check.

## Download from Drive (files over 10 MB)

Never change sharing on his original:
1. `copy_file` the video, title "TEMP-claude-download (will be trashed)".
2. `share_file` the copy with `permissionId: "anyoneWithLink"`, role reader.
3. `curl -sSL --max-time 550 -o raw.mp4 "https://drive.usercontent.google.com/download?id=<COPY_ID>&export=download&confirm=t"`
4. `trash_file` the copy right away; tell him the original stayed private.

Small assets through `download_file_content` (saved to a tool-results file; copy it from the path shown): white logo `1Nlb04n6lcMcvreQjs3E4DoIC57rmzRbG` (transparent PNG), music "quiet-pages 2" `1YC1dFC7oJDtEm95OUJGyF1_lApdXkled` (start at 20.5 s; first 20 s are near silent), "wanderer" `1KJ9u2Q78lUAEBHROy1BbXRoDPMLUVios`, "quiet-turning" `1c0dPKNru2sjXuk_QSLhBwk7dAeDs7f3d`. B-roll: Backgrounds `1cKaZXf5pS5i1CYUnPYSDxB1Fv2ZzlB0E`, Personal `1xVjHS0y6ci509JnhWLKLRoDete-4gQQX` (filenames are random: look at each image). The workspace cannot download Unsplash or news sites: if a photo is missing, send one message with Unsplash search links (`https://unsplash.com/s/photos/<term>?license=free`) and keep editing with text cards meanwhile. Article screenshots he takes himself go in Personal and are used with `"kind": "image"` receipts.

## Setup

pip, npm and huggingface are blocked; GitHub releases and clones work.

```bash
mkdir -p /tmp/reels/asr /tmp/reels/fonts && cd /tmp/reels/asr
curl -sSL -o s.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/v1.12.40/sherpa-onnx-v1.12.40-linux-x64-shared.tar.bz2 && tar xjf s.tar.bz2
curl -sSL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf m.tar.bz2
cd /tmp/reels && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google/fonts gfonts && cd gfonts
git sparse-checkout set ofl/archivo ofl/zillaslab ofl/newsreader ofl/dmmono ofl/jost ofl/playfairdisplay
G=ofl; F=/tmp/reels/fonts
cp "$G/archivo/Archivo[wdth,wght].ttf" $F/Archivo.ttf; cp "$G/archivo/Archivo-Italic[wdth,wght].ttf" $F/ArchivoItalic.ttf
cp $G/zillaslab/ZillaSlab-Bold.ttf $F/; cp "$G/newsreader/Newsreader[opsz,wght].ttf" $F/Newsreader.ttf
cp $G/dmmono/DMMono-Medium.ttf $F/; cp "$G/jost/Jost[wght].ttf" $F/Jost.ttf
cp "$G/playfairdisplay/PlayfairDisplay-Italic[wght].ttf" $F/PlayfairItalic.ttf
```

(If the clone is refused, call `mcp__claude-code-remote__add_repo` for google/fonts first.)

Transcription engine: extract `reels_edit.py` from the reels-editor skill and patch its trim step (segments cut one by one; the single concat graph runs out of memory on long 1080p videos, and breakdown.py reads the segment joins for its camera cuts):

```bash
python3 - <<'EOF'
import glob
p=(glob.glob('/mnt/skills/**/reels-editor/SKILL.md',recursive=True)+glob.glob('/root/.claude/skills/**/reels-editor/SKILL.md',recursive=True))[0]
s=open(p).read(); F='`'*3
code=s[s.index('## Engine: /tmp/reels/reels_edit.py'):].split(F+'python\n',1)[1].split('\n'+F,1)[0]
start=code.index('    vf, af = [], []'); end=code.index('    tdur = probe(trimmed)[3]')
new='''    trimmed = os.path.join(a.workdir, "trimmed.mp4")
    lst = os.path.join(a.workdir, "segs.txt")
    with open(lst, "w") as L:
        for i, (s, e) in enumerate(segs):
            sp = os.path.join(a.workdir, f"vseg{i:03d}.mp4")
            sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", a.input, "-t", f"{e - s:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", f"{fps:.3f}",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", sp])
            L.write(f"file '{os.path.abspath(sp)}'\\n")
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", trimmed])
'''
open('/tmp/reels/reels_edit.py','w').write(code[:start]+new+code[end:])
EOF
```

Save the engine at the end of this file as `/tmp/reels/breakdown.py` (it imports reels_edit from the same folder; fonts from `/tmp/reels/fonts`). Needs ffmpeg, numpy, cv2, Pillow (preinstalled).

## Prep and transcribe

His Teleprompter .mp4 is HEVC 1920x1080 with an extra data stream; map only video and audio:

```bash
cd /tmp/yt && ffmpeg -v error -y -i raw.mp4 -map 0:v:0 -map 0:a:0 -vf "scale=1920:1080" -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k prep.mp4
ASR_DIR=/tmp/reels/asr python3 /tmp/reels/reels_edit.py transcribe prep.mp4 work --lang id --noise-db -38 [--script script.txt]
```

`--noise-db -38` keeps soft word endings in his hotel-room audio. A vertical iPhone .mov: `-vf scale=1080:1920` instead (autorotates). The same `work/` folder serves both formats: the 9:16 version crops it (`"crop"`).

## cues.json

```json
{
 "series": "Lemak kamu keluar lewat mana?",
 "word_fixes": {"1914": "2014", "EJ": "AJ", "nafas": "napas"},
 "face_x": 0.5, "face_y": 0.36, "close": 1.2,
 "events": [
  {"type": "hook", "t": 0, "dur": 3.7, "text": "Lemak kamu keluar lewat mana?", "accent": ["mana?"]},
  {"type": "headline", "on": "Keringat", "dur": 3.4, "kicker": "Kamu mikirnya", "text": "Keringat? Dibakar jadi energi?"},
  {"type": "headline", "on": "pernah turun", "dur": 2.4, "kicker": "Pengalaman aku", "text": "Turun 18 kilo", "accent": ["18"]},
  {"type": "pip", "on": "aku juga dulu", "dur": 3.0, "image": "/tmp/yt/assets/old_photo.jpg", "bw": true},
  {"type": "chapter", "t": 28.5, "dur": 2.4, "n": 1, "text": "Ke mana sebenarnya lemak kamu pergi?"},
  {"type": "receipt", "kind": "paper", "on": "British Medical", "offset": -0.3, "dur": 4.3,
   "journal": "The BMJ", "year": 2014, "title": "When somebody loses weight, where does the fat go?",
   "authors": "Meerman & Brown · BMJ 2014;349:g7257", "date": "16 Des 2014",
   "body": "Ringkasan: dari 10 kg lemak yang dibakar, sekitar 8,4 kg keluar sebagai karbon dioksida lewat napas, dan 1,6 kg jadi air.",
   "highlight": "8,4 kg keluar sebagai karbon dioksida lewat napas"},
  {"type": "bars", "on": "Hasilnya", "dur": 5.0, "title": "Ke mana 10 kg lemak pergi?", "subtitle": "Meerman & Brown, BMJ 2014",
   "items": [["Napas (CO2)", 8.4, true], ["Air (pipis, keringat)", 1.6]], "unit": " kg", "fmt": "{:.1f}"},
  {"type": "steps", "on": "Mereka ngitung", "dur": 4.4, "title": "Satu molekul lemak dipecah", "items": ["Lemak dipecah", "Jadi CO2 + air", "Keluar lewat napas"]},
  {"type": "versus", "on": "Hasilnya", "dur": 5.0, "left": {"label": "Napas · 8,4 kg", "icon": "CO2", "hot": true}, "right": {"label": "Air · 1,6 kg", "icon": "H2O"}, "mid": "dari 10 kg"},
  {"type": "headline", "on": "organ utama", "dur": 3.2, "kicker": "Organ utama buang lemak", "text": "Paru-paru kamu", "accent": ["Paru-paru"]}
 ]
}
```

(This example lists every event type; a real cue file uses either the bars or the versus for one moment, never both back to back.)

For the 9:16 version of the same footage add `"crop": {"x": 0.5}, "captions": true, "face_y": 0.3, "close": 1.15` (x = where his face is across the 16:9 frame, 0 to 1). The 9:16 crop of his medium shot is already tight, so keep `close` at 1.1 to 1.15. In 9:16 use steps (stacked vertically) and versus rather than wide bar charts.

Event timing: `on` = phrase in the transcript (after `word_fixes`), searched after the previous event, so keep events in time order; `t` = seconds on the trimmed timeline; `offset` shifts either; `dur` seconds. The render prints every event's time: check them against the transcript.

Event types:
- `hook`: big two-tone headline from frame 0 (no kicker, no reveal, no fade-in). `accent` words in peach italic.
- `headline`: `kicker` (orange box, optional; `kicker_color`), `text` (caps), `accent` list, `reveal` (default true: words light up grey to white over `reveal_time`, default min(1.2 s, half the duration)), `scale`, `max_lines`. 16:9 at 80% height, 9:16 at 66%.
- `chapter`: `n`, `text` (a question), typewriter on a paper note. 2.4 to 3.2 s. The `series` text shows small at the top of every dark card.
- `receipt`: `kind` = `paper` (journal, year, title, authors, date, body, highlight), `article` (source, title, author, date, body, highlight), `quote` (source, body, highlight, author, date; white box behind the highlight), `image` (image path, `boxes` [[x0,y0,x1,y1] fractions] for highlighter boxes). The highlight wipes in from 18% to 48% of the card's time. Backdrop: his own frame, blurred and darkened (`"backdrop": "plain"` for the charcoal texture).
- `bars`: `title`, `subtitle`, `items` [ [label, value, highlight?] ], `unit`, `fmt`, `source`. Indonesian number format (8,4 and 1.200) automatically.
- `steps`: `title`, `items` (2 to 4 short labels); nodes light up in order.
- `versus`: `left`/`right` {label, image or icon text, hot, bw}, `mid` label.
- `pip`: `image`, `bw` (default true), `caption`, `tilt`; floats beside his head (16:9 right of the head, 9:16 at the shoulder), slides in.
- `cutaway`: full-frame `image` (slow push, `bw`, `dim`, `cx`/`cy`) or `video` (`ss` start); a headline can sit on top.

Global keys: `grade` ("default" = darker, desaturated, warm; or any ffmpeg filter; "" for none), `vignette` (0.5), `grain` (0; 4 to 8 adds film grain but costs about 60% more render time), `close` (zoom of the close camera), `cam_min`/`cam_max` (4 / 11 s between camera switches), `drift` (slow push inside each shot, 0.025), `face_x`/`face_y`, `captions`, `caption_y` (0.70), `caption_size` (58), `max_words` (3), `series`.

Density targets: first 60 s something new every 3 to 6 s (hook, headline, PiP, receipt). After that a headline every 15 to 25 s, a receipt for every fact, a chapter per section (3 to 5 per video), one data card per chapter. Never two full-screen cards back to back.

## Verify before sending

- Stream durations match (`ffprobe -show_entries stream=codec_type,duration`), size 1920x1080 or 1080x1920.
- Frames: frame 0 (hook visible), every headline mid-reveal and fully lit, every card at 20% and 80% (highlighter done), a close-camera moment (face not cropped), the end card, the last second. In 9:16: captions never on his face, PiP not on his face, nothing in the bottom 18% except captions.
- Every receipt's citation checked against the web source.
- Loudness about -16 LUFS (`ebur128`), true peak under -1 dBFS. Claude cannot listen: say so and offer a louder or softer bed (`--bed`, default -22 LUFS).
- Re-transcribe the last 4 s: the sign-off is complete.

## Engine: /tmp/reels/breakdown.py (tested Nov 2026 on "Lemak Kamu Keluar Lewat Mana", 16:9 and 9:16)

```python
#!/usr/bin/env python3
"""
breakdown.py - "Breakdown" documentary-explainer editor for AJ (16:9 YouTube and 9:16 Reels/Shorts).

Needs the transcribe stage of reels_edit.py first (work/trimmed.mp4 + work/transcript.json).

  python3 breakdown.py render WORKDIR cues.json out.mp4      # graphics, camera cuts, grade, grain
  python3 breakdown.py finish out.mp4 final.mp4 --music m.mp3 --logo logo_white.png [--music-ss 0]
  python3 breakdown.py still WORKDIR cues.json T out.png      # one composited frame at T seconds (for checks)

Fonts in FONT_DIR (default: fonts/ next to this file): Archivo.ttf, ArchivoItalic.ttf, ZillaSlab-Bold.ttf,
Newsreader.ttf, DMMono-Medium.ttf, Jost.ttf, PlayfairItalic.ttf.
"""
import sys, os, re, json, math, subprocess, shutil, argparse
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reels_edit import probe, find_phrase, make_chunks, norm  # noqa: E402

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))

PAL = {
    "bg": (16, 17, 20), "ink": (23, 24, 27), "paper": (237, 233, 224), "white": (255, 255, 255),
    "grey": (150, 154, 160), "dim": (95, 99, 106), "orange": (249, 115, 22), "peach": (255, 176, 120),
    "hl": (255, 228, 92), "card": (250, 250, 247),
}


# ------------------------------------------------------------------ helpers
_fc = {}


def font(name, size, wght=None, wdth=None, opsz=None):
    key = (name, int(size), wght, wdth, opsz)
    if key in _fc:
        return _fc[key]
    f = ImageFont.truetype(os.path.join(FONT_DIR, name), max(6, int(size)))
    try:
        axes = [a["name"] for a in f.get_variation_axes()]
        vals = []
        for a in axes:
            a = a.decode() if isinstance(a, bytes) else a
            if a == "Weight":
                vals.append(wght or 400)
            elif a == "Width":
                vals.append(wdth or 100)
            elif a == "Optical Size":
                vals.append(opsz or 18)
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    _fc[key] = f
    return f


def HEAD(size, italic=False, w=850, wd=92):
    return font("ArchivoItalic.ttf" if italic else "Archivo.ttf", size, w, wd)


def SERIF(size, w=450):
    return font("Newsreader.ttf", size, w, opsz=36 if size > 40 else 16)


def MONO(size):
    return font("DMMono-Medium.ttf", size)


def SLAB(size):
    return font("ZillaSlab-Bold.ttf", size)


_D = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def tw(s, f):
    return _D.textlength(s, font=f)


def wrap(words, f, maxw, gap):
    lines, cur, cw = [], [], 0
    for w in words:
        ww = tw(w, f)
        if cur and cw + gap + ww > maxw:
            lines.append(cur)
            cur, cw = [], 0
        cw = ww if not cur else cw + gap + ww
        cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def shadow_layer(im, blur, dy, alpha=170):
    a = np.asarray(im)[..., 3].astype(np.float32) * alpha / 255.0
    sh = np.zeros(np.asarray(im).shape, np.uint8)
    sh[..., 3] = a.astype(np.uint8)
    s = Image.fromarray(sh, "RGBA").filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(s, (0, int(dy)))
    out.alpha_composite(im)
    return out


_BL = {}


def _prep(im):
    """crop to the visible area once, keep integer rgb + alpha (0..256) for fast blending"""
    k = id(im)
    hit = _BL.get(k)
    if hit is not None and hit[0] is im:
        return hit[1]
    arr = np.asarray(im)
    a = arr[..., 3]
    ys = np.where(a.max(axis=1) > 0)[0]
    xs = np.where(a.max(axis=0) > 0)[0]
    if len(ys) == 0:
        res = None
    else:
        y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
        sub = arr[y0:y1, x0:x1]
        res = (int(x0), int(y0), sub[..., :3].astype(np.uint16), sub[..., 3:4].astype(np.uint16) + (sub[..., 3:4].astype(np.uint16) >> 7))
    if len(_BL) > 400:
        _BL.clear()
    _BL[k] = (im, res)
    return res


def blend(frame, im, x, y, alpha=1.0):
    if alpha <= 0.003:
        return
    pr = _prep(im)
    if pr is None:
        return
    ox, oy, rgb, a = pr
    H, W = frame.shape[:2]
    x, y = int(round(x)) + ox, int(round(y)) + oy
    ih, iw = rgb.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + iw), min(H, y + ih)
    if x1 <= x0 or y1 <= y0:
        return
    s_rgb = rgb[y0 - y:y1 - y, x0 - x:x1 - x]
    s_a = a[y0 - y:y1 - y, x0 - x:x1 - x]
    if alpha < 0.999:
        s_a = (s_a * int(alpha * 256)) >> 8
    reg = frame[y0:y1, x0:x1].astype(np.uint16)
    frame[y0:y1, x0:x1] = ((s_rgb * s_a + reg * (256 - s_a)) >> 8).astype(np.uint8)


def cover(img, W, H, scale=1.0, cx=0.5, cy=0.5):
    iw, ih = img.size
    s = max(W / iw, H / ih) * scale
    im = img.resize((max(W, int(iw * s + 1)), max(H, int(ih * s + 1))), Image.BILINEAR)
    l = int((im.size[0] - W) * cx)
    t = int((im.size[1] - H) * cy)
    return im.crop((l, t, l + W, t + H))


def load_rgb(path):
    return Image.open(path).convert("RGB")


# ------------------------------------------------------------------ the style
class Style:
    def __init__(self, W, H, cues):
        self.W, self.H, self.cues = W, H, cues
        self.v = H > W                                    # vertical 9:16
        self.U = min(W, H) / 1080.0
        self.cache = {}
        self.series = cues.get("series", "")
        self.bg = self.texture()

    # dark documentary backdrop: charcoal, soft centre light, dust, faint HUD lines
    def texture(self):
        W, H, U = self.W, self.H, self.U
        rng = np.random.default_rng(7)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * 0.5) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.75)) ** 2)
        base = np.clip(1.0 - r, 0, 1) ** 1.6
        img = np.zeros((H, W, 3), np.float32)
        for c in range(3):
            img[..., c] = PAL["bg"][c] + base * 26
        noise = rng.normal(0, 5, (H // 2, W // 2)).astype(np.float32)
        img += cv2.resize(noise, (W, H))[..., None]
        for _ in range(int(160 * W * H / (1920 * 1080))):               # dust
            x, y = rng.integers(0, W), rng.integers(0, H)
            cv2.circle(img, (int(x), int(y)), int(rng.integers(1, 3)), (70, 70, 72), -1)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        m = int(60 * U)
        col = (48, 50, 55)
        d.line((m, m, W - m, m), fill=col, width=max(1, int(1.5 * U)))
        d.line((m, H - m, W - m, H - m), fill=col, width=max(1, int(1.5 * U)))
        for (x, y) in [(m, m), (W - m, m), (m, H - m), (W - m, H - m)]:
            d.line((x - 10 * U, y, x + 10 * U, y), fill=(90, 92, 98), width=max(1, int(2 * U)))
            d.line((x, y - 10 * U, x, y + 10 * U), fill=(90, 92, 98), width=max(1, int(2 * U)))
        if self.series:
            d.text((m + 30 * U, m - 14 * U), self.series.upper(), font=MONO(18 * U), fill=(110, 113, 120), anchor="ls")
        return np.asarray(im).copy()

    # ---------------- headline: red-orange kicker box + bold caps, words light up grey -> white
    def headline_layout(self, h):
        U, W = self.U, self.W
        size = h.get("size", 76 if self.v else 66) * U * h.get("scale", 1.0)
        maxw = W * (0.86 if self.v else 0.62)
        text = h["text"].upper() if h.get("caps", True) else h["text"]
        accents = {norm(a) for a in h.get("accent", [])}
        words = text.split()
        f, fi = HEAD(size), HEAD(size, True)
        gap = size * 0.26
        while True:
            fonts = [fi if norm(w) in accents else f for w in words]
            lines, cur, cw = [], [], 0
            for w, fo in zip(words, fonts):
                ww = tw(w, fo)
                if cur and cw + gap + ww > maxw:
                    lines.append(cur); cur, cw = [], 0
                cw = ww if not cur else cw + gap + ww
                cur.append((w, fo, norm(w) in accents))
            lines.append(cur)
            if len(lines) <= h.get("max_lines", 3) or size < 30 * U:
                break
            size -= 3 * U
            f, fi, gap = HEAD(size), HEAD(size, True), size * 0.26
        return size, lines, gap

    def headline(self, h, p):
        """p = reveal progress 0..1 (words turn from grey to white in order)"""
        size, lines, gap = self.headline_layout(h)
        n = sum(len(l) for l in lines)
        q = round(p * n * 3) / 3.0
        key = ("hl", json.dumps(h, sort_keys=True), q)
        if key in self.cache:
            return self.cache[key]
        U, W = self.U, self.W
        kicker = h.get("kicker", "")
        fk = HEAD(size * 0.42, w=800, wd=100)
        lh = size * 1.02
        kh = int(size * 0.62) if kicker else 0
        Hc = int(kh + (size * 0.25 if kicker else 0) + lh * len(lines) + size * 0.5)
        im = Image.new("RGBA", (W, Hc), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        y = 0
        if kicker:
            kt = kicker.upper()
            kw = tw(kt, fk) + size * 0.36
            x0 = (W - kw) / 2
            d.rectangle((x0, 0, x0 + kw, kh), fill=PAL[h.get("kicker_color", "orange")] + (255,))
            d.text((W / 2, kh / 2 + size * 0.02), kt, font=fk, fill=(255, 255, 255, 255), anchor="mm")
            y = kh + size * 0.22
        i = 0
        for line in lines:
            widths = [tw(w, fo) for w, fo, a in line]
            x = (W - (sum(widths) + gap * (len(line) - 1))) / 2
            for (w, fo, acc), ww in zip(line, widths):
                lit = min(1.0, max(0.0, q - i))
                base = PAL["peach"] if acc else PAL["white"]
                if h.get("reveal", True):
                    col = tuple(int(90 + (c - 90) * lit) for c in base) + (int(140 + 115 * lit),)
                else:
                    col = base + (255,)
                d.text((x, y + size * 0.86), w, font=fo, fill=col, anchor="ls")
                x += ww + gap
                i += 1
            y += lh
        out = shadow_layer(im, 10 * U, 3 * U, 200)
        self.cache[key] = out
        return out

    # ---------------- running captions (9:16 only)
    def caption(self, chunk, cur):
        key = ("cap", tuple(w[0] for w in chunk), cur)
        if key in self.cache:
            return self.cache[key]
        U, W = self.U, self.W
        size = self.cues.get("caption_size", 58) * U
        f = HEAD(size, w=800, wd=96)
        words = [re.sub(r"[,.;:!?]+$", "", w[0]).upper() for w in chunk]
        gap = size * 0.28
        widths = [tw(w, f) for w in words]
        total = sum(widths) + gap * (len(words) - 1)
        if total > W * 0.9:
            f = HEAD(size * W * 0.9 / total, w=800, wd=96)
            widths = [tw(w, f) for w in words]
            gap *= W * 0.9 / total
            total = sum(widths) + gap * (len(words) - 1)
        im = Image.new("RGBA", (W, int(size * 1.6)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        x = (W - total) / 2
        for i, (w, ww) in enumerate(zip(words, widths)):
            d.text((x, size * 1.15), w, font=f, fill=(PAL["peach"] if i == cur else PAL["white"]) + (255,), anchor="ls")
            x += ww + gap
        out = shadow_layer(im, 8 * U, 3 * U, 220)
        self.cache[key] = out
        return out

    # ---------------- chapter: paper note with paperclip, typewriter question
    def chapter(self, c, p):
        U, W, H = self.U, self.W, self.H
        text = c["text"].upper()
        n_chars = len(text)
        typed = int(round(min(1.0, p / 0.6) * n_chars))
        blink = int(p * 8) % 2 == 0
        key = ("ch", json.dumps(c, sort_keys=True), typed, blink)
        if key in self.cache:
            return self.cache[key]
        pw = int(W * (0.86 if self.v else 0.56))
        size = (64 if self.v else 58) * U
        f = SLAB(size)
        lines = wrap(text.split(), f, pw - 120 * U, tw(" ", f))
        ph = int(150 * U + len(lines) * size * 1.08 + 90 * U)
        paper = np.zeros((ph, pw, 4), np.uint8)
        paper[..., :3] = PAL["paper"]
        paper[..., 3] = 255
        rng = np.random.default_rng(3)
        paper[..., :3] = np.clip(paper[..., :3].astype(np.int16) + rng.normal(0, 4, (ph, pw, 1)).astype(np.int16), 0, 255).astype(np.uint8)
        pim = Image.fromarray(paper, "RGBA")
        d = ImageDraw.Draw(pim)
        mx = int(60 * U)
        lab = f"CHAPTER {int(c.get('n', 1)):02d}"
        d.text((mx, 78 * U), lab, font=MONO(24 * U), fill=PAL["orange"] + (255,), anchor="ls")
        lw = tw(lab, MONO(24 * U))
        d.line((mx + lw + 16 * U, 70 * U, pw - mx, 70 * U), fill=PAL["orange"] + (255,), width=max(1, int(2 * U)))
        y = 92 * U + size
        left = typed
        last_xy = (mx, y)
        for ln in lines:
            s = " ".join(ln)
            part = s[:max(0, left)]
            d.text((mx, y), part, font=f, fill=PAL["ink"] + (255,), anchor="ls")
            last_xy = (mx + tw(part, f), y) if left > 0 or last_xy == (mx, y) else last_xy
            left -= len(s) + 1
            if left < 0:
                break
            y += size * 1.08
        if blink or typed < n_chars:
            cx, cy = last_xy
            d.rectangle((cx + 4 * U, cy - size * 0.78, cx + 8 * U, cy + size * 0.08), fill=PAL["ink"] + (255,))
        # paperclip
        cxp, cyp = pw - 110 * U, -30 * U
        clip = Image.new("RGBA", (int(70 * U), int(150 * U)), (0, 0, 0, 0))
        dc = ImageDraw.Draw(clip)
        g = (160, 162, 166, 255)
        wdt = max(2, int(5 * U))
        dc.rounded_rectangle((4 * U, 4 * U, 62 * U, 140 * U), radius=int(28 * U), outline=g, width=wdt)
        dc.rounded_rectangle((18 * U, 22 * U, 48 * U, 110 * U), radius=int(15 * U), outline=g, width=wdt)
        pim_big = Image.new("RGBA", (pw + int(60 * U), ph + int(80 * U)), (0, 0, 0, 0))
        pim_big.alpha_composite(pim, (0, int(40 * U)))
        pim_big.alpha_composite(clip, (int(cxp), int(40 * U + cyp)))
        rot = pim_big.rotate(c.get("tilt", -1.2), resample=Image.BICUBIC, expand=True)
        out = shadow_layer(rot, 22 * U, 14 * U, 200)
        self.cache[key] = out
        return out

    # ---------------- receipt cards: article / paper / quote / image
    def _body_layout(self, body, f, maxw, highlight):
        words = body.split()
        gap = tw(" ", f)
        lines = wrap(words, f, maxw, gap)
        hl = [norm(x) for x in highlight.split()] if highlight else []
        flat = [w for ln in lines for w in ln]
        marks = [False] * len(flat)
        if hl:
            nf = [norm(w) for w in flat]
            for i in range(len(nf) - len(hl) + 1):
                if nf[i:i + len(hl)] == hl:
                    for j in range(len(hl)):
                        marks[i + j] = True
                    break
        return lines, marks, gap

    def receipt(self, r, p):
        kind = r.get("kind", "article")
        hp = smooth((p - 0.18) / 0.3)                                 # highlighter wipe
        q = round(hp * 20) / 20.0
        key = ("rc", json.dumps(r, sort_keys=True), q)
        if key in self.cache:
            return self.cache[key]
        U, W, H = self.U, self.W, self.H
        if kind == "image":
            out = self._receipt_image(r, q)
        elif kind == "quote":
            out = self._receipt_quote(r, q)
        else:
            out = self._receipt_card(r, q)
        self.cache[key] = out
        return out

    def _hl_spans(self, d, lines, marks, f, x0, y0, lh, gap, q, color, text_col, hl_text_col=None, box=False):
        """draw body text with highlight behind the marked words; q = wipe progress"""
        U = self.U
        spans, i, y = [], 0, y0
        for ln in lines:
            x = x0
            for w in ln:
                ww = tw(w, f)
                if marks[i]:
                    spans.append((x, y, ww, w))
                x += ww + gap
                i += 1
            y += lh
        total = sum(s[2] for s in spans) or 1
        done = q * total
        for (x, y, ww, w) in spans:
            seg = min(ww, max(0.0, done))
            done -= ww
            if seg > 0:
                pad = 4 * U
                d.rectangle((x - pad, y - lh * 0.62, x + seg + pad + (gap if seg >= ww else 0) * 0.5, y + lh * 0.16), fill=color)
        i, y = 0, y0
        for ln in lines:
            x = x0
            for w in ln:
                col = hl_text_col if (marks[i] and hl_text_col and q > 0.99) else text_col
                d.text((x, y), w, font=f, fill=col, anchor="ls")
                x += tw(w, f) + gap
                i += 1
            y += lh

    def _receipt_card(self, r, q):
        U, W, H = self.U, self.W, self.H
        cw = int(W * (0.88 if self.v else 0.62))
        pad = int(58 * U)
        inner = cw - 2 * pad
        paper = r.get("kind") == "paper"
        ft = SERIF(66 * U if self.v else 52 * U, 600)
        tl = wrap(r.get("title", "").split(), ft, inner, tw(" ", ft))
        fb = SERIF(46 * U if self.v else 36 * U, 420)
        lines, marks, gap = self._body_layout(r.get("body", ""), fb, inner, r.get("highlight", ""))
        lh_t, lh_b = ft.size * 1.18, fb.size * 1.5
        ch = int(pad + 40 * U + len(tl) * lh_t + 70 * U + (len(lines) * lh_b + 40 * U if lines else 0) + pad * 0.6)
        im = Image.new("RGBA", (cw, ch), PAL["card"] + (255,))
        d = ImageDraw.Draw(im)
        y = pad + 6 * U
        top = (f"{r.get('journal', r.get('source', ''))} · {r.get('year', '')}" if paper else r.get("source", "")).upper()
        if paper:
            d.rounded_rectangle((pad, y - 26 * U, pad + tw("JURNAL", MONO(18 * U)) + 26 * U, y + 8 * U), radius=int(16 * U), fill=PAL["ink"] + (255,))
            d.text((pad + 13 * U, y), "JURNAL", font=MONO(18 * U), fill=(255, 255, 255, 255), anchor="ls")
            d.text((pad + tw("JURNAL", MONO(18 * U)) + 44 * U, y), top, font=MONO(20 * U), fill=(110, 112, 118, 255), anchor="ls")
        else:
            d.text((pad, y), top, font=MONO(20 * U), fill=(200, 40, 40, 255) if r.get("source_red", True) else (110, 112, 118, 255), anchor="ls")
        y += 30 * U + lh_t * 0.8
        for ln in tl:
            d.text((pad, y), " ".join(ln), font=ft, fill=PAL["ink"] + (255,), anchor="ls")
            y += lh_t
        meta = r.get("authors", r.get("author", ""))
        fm = MONO(19 * U)
        y += 4 * U
        x = pad
        if meta:
            d.text((x, y), meta, font=fm, fill=(110, 112, 118, 255), anchor="ls")
            x += tw(meta, fm) + 24 * U
        if r.get("date"):
            dw = tw(r["date"], fm)
            d.rectangle((x - 6 * U, y - 22 * U, x + dw + 6 * U, y + 7 * U), fill=PAL["hl"] + (255,))
            d.text((x, y), r["date"], font=fm, fill=PAL["ink"] + (255,), anchor="ls")
        y += 26 * U
        if lines:
            d.line((pad, y, cw - pad, y), fill=(220, 220, 214, 255), width=max(1, int(2 * U)))
            y += 22 * U + lh_b * 0.75
            self._hl_spans(d, lines, marks, fb, pad, y, lh_b, gap, q, PAL["hl"] + (255,), (52, 54, 58, 255))
        return shadow_layer(im, 30 * U, 18 * U, 220)

    def _receipt_quote(self, r, q):
        U, W, H = self.U, self.W, self.H
        cw = int(W * (0.86 if self.v else 0.6))
        fb = SERIF(46 * U if self.v else 40 * U, 430)
        lines, marks, gap = self._body_layout(r.get("body", ""), fb, cw, r.get("highlight", ""))
        lh = fb.size * 1.55
        ch = int(110 * U + len(lines) * lh + 90 * U)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        src = r.get("source", "").upper()
        fs = HEAD(30 * U, w=850, wd=100)
        d.text((0, 50 * U), src, font=fs, fill=PAL["white"] + (255,), anchor="ls")
        d.line((0, 72 * U, 70 * U, 72 * U), fill=PAL["orange"] + (255,), width=max(2, int(4 * U)))
        self._hl_spans(d, lines, marks, fb, 0, 110 * U + lh * 0.7, lh, gap, q, (245, 245, 240, 255),
                       (205, 207, 212, 255), hl_text_col=PAL["ink"] + (255,))
        if r.get("date") or r.get("author"):
            d.text((0, ch - 20 * U), " · ".join(x for x in [r.get("author", ""), r.get("date", "")] if x),
                   font=MONO(20 * U), fill=(140, 143, 150, 255), anchor="ls")
        return shadow_layer(im, 8 * U, 3 * U, 200)

    def _receipt_image(self, r, q):
        U, W, H = self.U, self.W, self.H
        img = Image.open(r["image"]).convert("RGB")
        mw, mh = W * (0.88 if self.v else 0.7), H * (0.62 if self.v else 0.72)
        s = min(mw / img.size[0], mh / img.size[1])
        img = img.resize((int(img.size[0] * s), int(img.size[1] * s)), Image.LANCZOS).convert("RGBA")
        if r.get("boxes"):
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            for b in r["boxes"]:
                x0, y0, x1, y1 = b[0] * img.size[0], b[1] * img.size[1], b[2] * img.size[0], b[3] * img.size[1]
                d.rectangle((x0, y0, x0 + (x1 - x0) * q, y1), fill=PAL["hl"] + (110,))
            img = Image.alpha_composite(img, ov)
        fr = Image.new("RGBA", (img.size[0] + int(12 * U), img.size[1] + int(12 * U)), (255, 255, 255, 255))
        fr.alpha_composite(img, (int(6 * U), int(6 * U)))
        return shadow_layer(fr, 30 * U, 18 * U, 220)

    # ---------------- bars
    def bars(self, b, p):
        q = round(p * 30) / 30.0
        key = ("bars", json.dumps(b, sort_keys=True), q)
        if key in self.cache:
            return self.cache[key]
        U, W, H = self.U, self.W, self.H
        items = b["items"]
        cw = int(W * (0.86 if self.v else 0.62))
        rowh = (120 if self.v else 112) * U
        ch = int(170 * U + rowh * len(items) + 60 * U)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((0, 56 * U), b.get("title", ""), font=HEAD(58 * U, w=850, wd=96), fill=PAL["white"] + (255,), anchor="ls")
        if b.get("subtitle"):
            d.text((0, 96 * U), b["subtitle"].upper(), font=MONO(20 * U), fill=(140, 143, 150, 255), anchor="ls")
        fl = HEAD(38 * U, w=700, wd=100)
        lab_w = max(tw(it[0], fl) for it in items) + 30 * U
        maxv = max(float(it[1]) for it in items) or 1
        bx0, bx1 = lab_w, cw - 190 * U
        y = 150 * U
        for i, it in enumerate(items):
            label, val = it[0], float(it[1])
            hot = len(it) > 2 and it[2]
            g = ease_out((p - 0.12 - i * 0.08) / 0.45)
            d.text((0, y + rowh * 0.55), label, font=fl, fill=PAL["white"] + (255,), anchor="ls")
            d.rectangle((bx0, y + rowh * 0.14, bx1, y + rowh * 0.66), fill=(255, 255, 255, 22))
            L = (bx1 - bx0) * val / maxv * g
            if L > 1:
                d.rectangle((bx0, y + rowh * 0.14, bx0 + L, y + rowh * 0.66), fill=(PAL["orange"] if hot else (205, 207, 212)) + (255,))
            vs = b.get("fmt", "{:,.0f}").format(val * g).replace(",", "#").replace(".", ",").replace("#", ".") + b.get("unit", "")
            d.text((bx0 + L + 18 * U, y + rowh * 0.57), vs, font=HEAD(42 * U, w=850), fill=PAL["white"] + (int(255 * min(1, g * 3)),), anchor="ls")
            y += rowh
        if b.get("source"):
            d.text((0, ch - 12 * U), ("Sumber: " + b["source"]).upper(), font=MONO(17 * U), fill=(120, 123, 130, 255), anchor="ls")
        out = shadow_layer(im, 8 * U, 3 * U, 180)
        self.cache[key] = out
        return out

    # ---------------- steps: nodes light up in order along a line
    def steps(self, s, p):
        q = round(p * 30) / 30.0
        key = ("st", json.dumps(s, sort_keys=True), q)
        if key in self.cache:
            return self.cache[key]
        if self.v:
            out = self._steps_v(s, p)
            self.cache[key] = out
            return out
        U, W, H = self.U, self.W, self.H
        items = s["items"]
        n = len(items)
        cw = int(W * (0.9 if self.v else 0.7))
        r = (62 if self.v else 56) * U
        ch = int(r * 2 + 190 * U + (80 * U if s.get("title") else 0))
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        y0 = 0
        if s.get("title"):
            ft = HEAD(40 * U, w=850)
            d.text((cw / 2, 46 * U), s["title"], font=ft, fill=PAL["white"] + (255,), anchor="ms")
            y0 = 80 * U
        cy = y0 + r + 10 * U
        xs = [cw * (i + 0.5) / n for i in range(n)]
        fl = HEAD(26 * U if self.v else 24 * U, w=750, wd=100)
        span = 0.15 + 0.6
        for i in range(n):
            on = smooth((p - 0.15 - i * 0.6 / n) / 0.12)
            if i < n - 1:
                seg = smooth((p - 0.15 - i * 0.6 / n) / (0.6 / n))
                d.line((xs[i] + r, cy, xs[i + 1] - r, cy), fill=(70, 72, 78, 255), width=max(2, int(4 * U)))
                if seg > 0:
                    d.line((xs[i] + r, cy, xs[i] + r + (xs[i + 1] - xs[i] - 2 * r) * seg, cy), fill=PAL["orange"] + (255,), width=max(2, int(5 * U)))
            fill = tuple(int(40 + (c - 40) * on) for c in PAL["orange"]) + (255,)
            d.ellipse((xs[i] - r, cy - r, xs[i] + r, cy + r), fill=fill, outline=(120, 123, 130, 255) if on < 0.5 else PAL["orange"] + (255,), width=max(2, int(3 * U)))
            d.text((xs[i], cy + 2 * U), str(i + 1), font=HEAD(r * 0.95, w=850), fill=(255, 255, 255, int(120 + 135 * on)), anchor="mm")
            words = items[i].upper().split()
            lines = wrap(words, fl, cw / n - 20 * U, tw(" ", fl))
            yy = cy + r + 44 * U
            for ln in lines[:3]:
                d.text((xs[i], yy), " ".join(ln), font=fl, fill=(255, 255, 255, int(110 + 145 * on)), anchor="ms")
                yy += fl.size * 1.15
        out = shadow_layer(im, 8 * U, 3 * U, 180)
        self.cache[key] = out
        return out

    def _steps_v(self, s, p):
        U, W = self.U, self.W
        items, n = s["items"], len(s["items"])
        cw = int(W * 0.84)
        r = 62 * U
        gapy = 230 * U
        top = 130 * U if s.get("title") else 20 * U
        ch = int(top + gapy * (n - 1) + 2 * r + 40 * U)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if s.get("title"):
            d.text((0, 70 * U), s["title"], font=HEAD(54 * U, w=850), fill=PAL["white"] + (255,), anchor="ls")
        x = r + 6 * U
        fl = HEAD(46 * U, w=800, wd=96)
        for i in range(n):
            cy = top + r + i * gapy
            on = smooth((p - 0.15 - i * 0.6 / n) / 0.12)
            if i < n - 1:
                seg = smooth((p - 0.15 - i * 0.6 / n) / (0.6 / n))
                d.line((x, cy + r, x, cy + gapy - r), fill=(70, 72, 78, 255), width=max(2, int(5 * U)))
                if seg > 0:
                    d.line((x, cy + r, x, cy + r + (gapy - 2 * r) * seg), fill=PAL["orange"] + (255,), width=max(2, int(6 * U)))
            fill = tuple(int(40 + (c - 40) * on) for c in PAL["orange"]) + (255,)
            d.ellipse((x - r, cy - r, x + r, cy + r), fill=fill, outline=(120, 123, 130, 255) if on < 0.5 else PAL["orange"] + (255,), width=max(2, int(3 * U)))
            d.text((x, cy + 2 * U), str(i + 1), font=HEAD(r * 0.95, w=850), fill=(255, 255, 255, int(120 + 135 * on)), anchor="mm")
            lines = wrap(items[i].upper().split(), fl, cw - x - r - 40 * U, tw(" ", fl))
            yy = cy - (len(lines) - 1) * fl.size * 0.55 + fl.size * 0.35
            for ln in lines[:3]:
                d.text((x + r + 36 * U, yy), " ".join(ln), font=fl, fill=(255, 255, 255, int(110 + 145 * on)), anchor="ls")
                yy += fl.size * 1.1
        return shadow_layer(im, 8 * U, 3 * U, 180)

    # ---------------- versus: two circles, dashed link, label in the middle
    def versus(self, s, p):
        q = round(p * 24) / 24.0
        key = ("vs", json.dumps(s, sort_keys=True), q)
        if key in self.cache:
            return self.cache[key]
        U, W, H = self.U, self.W, self.H
        cw = int(W * (0.9 if self.v else 0.62))
        r = (150 if self.v else 120) * U
        ch = int(2 * r + 150 * U)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cy = r + 10 * U
        xs = [r + 20 * U, cw - r - 20 * U]
        for i, side in enumerate([s["left"], s["right"]]):
            a = ease_out((p - i * 0.12) / 0.35)
            if a <= 0:
                continue
            rr = r * (0.85 + 0.15 * a)
            if side.get("image"):
                ph = cover(load_rgb(side["image"]), int(2 * rr), int(2 * rr))
                if side.get("bw", True):
                    ph = ph.convert("L").convert("RGB")
                m = Image.new("L", ph.size, 0)
                ImageDraw.Draw(m).ellipse((0, 0, ph.size[0] - 1, ph.size[1] - 1), fill=int(255 * a))
                im.paste(ph, (int(xs[i] - rr), int(cy - rr)), m)
            else:
                d.ellipse((xs[i] - rr, cy - rr, xs[i] + rr, cy + rr), fill=(38, 40, 45, int(255 * a)))
                d.text((xs[i], cy), side.get("icon", side["label"][:1]).upper(), font=HEAD(rr * 0.8, w=850), fill=(255, 255, 255, int(255 * a)), anchor="mm")
            d.ellipse((xs[i] - rr, cy - rr, xs[i] + rr, cy + rr), outline=(PAL["orange"] if side.get("hot") else (230, 230, 230)) + (int(255 * a),), width=max(2, int(4 * U)))
            d.text((xs[i], cy + r + 66 * U), side["label"], font=HEAD((44 if self.v else 34) * U, w=800, wd=100), fill=(255, 255, 255, int(255 * a)), anchor="ms")
        k = smooth((p - 0.3) / 0.35)
        x0, x1 = xs[0] + r + 14 * U, xs[1] - r - 14 * U
        x = x0
        while x < x0 + (x1 - x0) * k:
            d.line((x, cy, min(x + 16 * U, x1), cy), fill=PAL["peach"] + (255,), width=max(2, int(4 * U)))
            x += 30 * U
        if s.get("mid") and k > 0.9:
            fm = HEAD((34 if self.v else 26) * U, w=800, wd=100)
            mt = s["mid"].upper()
            mw = tw(mt, fm) + 30 * U
            d.rectangle((cw / 2 - mw / 2, cy - fm.size * 0.9, cw / 2 + mw / 2, cy + fm.size * 0.9), fill=PAL["orange"] + (255,))
            d.text((cw / 2, cy + 2 * U), mt, font=fm, fill=(255, 255, 255, 255), anchor="mm")
        out = shadow_layer(im, 10 * U, 4 * U, 180)
        self.cache[key] = out
        return out

    # ---------------- picture-in-picture photo beside his head
    def pip(self, e):
        key = ("pip", json.dumps(e, sort_keys=True))
        if key in self.cache:
            return self.cache[key]
        U, W, H = self.U, self.W, self.H
        bw_ = int(W * (0.40 if self.v else 0.27))
        img = load_rgb(e["image"])
        bh = int(bw_ * min(1.25, img.size[1] / img.size[0]))
        ph = cover(img, bw_, bh)
        if e.get("bw", True):
            ph = Image.fromarray(cv2.cvtColor(cv2.cvtColor(np.asarray(ph), cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB))
        b = int(6 * U)
        fr = Image.new("RGBA", (bw_ + 2 * b, bh + 2 * b + (int(46 * U) if e.get("caption") else 0)), (245, 245, 242, 255))
        fr.paste(ph, (b, b))
        if e.get("caption"):
            ImageDraw.Draw(fr).text((b + 8 * U, bh + b + 34 * U), e["caption"].upper(), font=MONO(18 * U), fill=(60, 62, 66, 255), anchor="ls")
        rot = fr.rotate(e.get("tilt", 2.0), resample=Image.BICUBIC, expand=True)
        out = shadow_layer(rot, 18 * U, 10 * U, 210)
        self.cache[key] = out
        return out

    def endcard(self, logo_path, t, T, subscribe):
        """end card frame at time t of T seconds (dark backdrop, logo, handle, 'your fat loss coach')"""
        U, W, H = self.U, self.W, self.H
        key = ("end",)
        if key not in self.cache:
            base = Image.fromarray(self.bg).convert("RGBA")
            logo = Image.open(logo_path).convert("RGBA")
            ls = int((620 if self.v else 420) * U)
            logo = logo.resize((ls, int(ls * logo.size[1] / logo.size[0])), Image.LANCZOS)
            txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(txt)
            cy = H * (0.4 if self.v else 0.36)
            yb = cy + logo.size[1] / 2 + 30 * U
            if subscribe:
                fk = HEAD(30 * U, w=850, wd=100)
                sw = tw("SUBSCRIBE", fk) + 40 * U
                d.rectangle((W / 2 - sw / 2, yb, W / 2 + sw / 2, yb + 54 * U), fill=PAL["orange"] + (255,))
                d.text((W / 2, yb + 29 * U), "SUBSCRIBE", font=fk, fill=(255, 255, 255, 255), anchor="mm")
                yb += 90 * U
            fh = font("Jost.ttf", 44 * U, 500)
            handle = "@ajjonathanong"
            trk = 8 * U
            wsum = sum(tw(ch, fh) for ch in handle) + trk * (len(handle) - 1)
            x = W / 2 - wsum / 2
            for ch in handle:
                d.text((x, yb + 50 * U), ch, font=fh, fill=(255, 255, 255, 255), anchor="ls")
                x += tw(ch, fh) + trk
            d.line((W / 2 - 30 * U, yb + 86 * U, W / 2 + 30 * U, yb + 86 * U), fill=(255, 255, 255, 200), width=max(1, int(2 * U)))
            d.text((W / 2, yb + 170 * U), "your fat loss coach", font=font("PlayfairItalic.ttf", 66 * U, 500), fill=PAL["peach"] + (255,), anchor="ms")
            self.cache[key] = (base, logo, txt, cy)
        base, logo, txt, cy = self.cache[key]
        fr = np.asarray(base.convert("RGB")).copy()
        a = smooth((t - 0.5) / 1.0)
        sc = 0.95 + 0.05 * smooth((t - 0.5) / 3.0)
        lg = logo.resize((int(logo.size[0] * sc), int(logo.size[1] * sc)), Image.BILINEAR)
        blend(fr, lg, (W - lg.size[0]) / 2, cy - lg.size[1] / 2, a)
        blend(fr, txt, 0, 0, smooth((t - 1.2) / 0.9))
        m = smooth((T - t) / 1.6)
        return (fr.astype(np.float32) * m).astype(np.uint8)


# ------------------------------------------------------------------ timeline
FULL = {"chapter", "receipt", "bars", "steps", "versus", "cutaway"}


def build_timeline(workdir, cues, W, H, dur, words):
    evs, notes, last = [], [], 0.0
    defaults = {"headline": 2.6, "hook": 3.5, "chapter": 3.0, "receipt": 4.5, "bars": 4.5, "steps": 4.5,
                "versus": 3.5, "cutaway": 2.5, "pip": 3.0}
    for e in cues.get("events", []):
        e = dict(e)
        t = e.get("t")
        if t is None:
            t = find_phrase(words, e.get("on", ""), after=last - 0.01) if e.get("on") else None
            if t is None and e.get("on"):
                t = find_phrase(words, e["on"])
                if t is not None:
                    notes.append(f"{e['type']} '{e['on']}' found at {t:.1f}s, before the previous event: keep events in time order.")
            if t is None:
                notes.append(f"{e['type']} '{e.get('text', e.get('title', e.get('on', '')))}' skipped: phrase '{e.get('on')}' not found.")
                continue
            last = t
        t = max(0.0, t + e.get("offset", 0.0))
        d_ = e.get("dur", defaults.get(e["type"], 3.0))
        e["s"], e["e"] = t, min(dur, t + d_)
        evs.append(e)
    full = sorted([e for e in evs if e["type"] in FULL], key=lambda e: e["s"])
    for a, b in zip(full, full[1:]):
        if a["e"] > b["s"]:
            notes.append(f"{a['type']} at {a['s']:.1f}s shortened to end at {b['s']:.1f}s (next full-screen card).")
            a["e"] = b["s"]
    over = sorted([e for e in evs if e["type"] in ("headline", "hook")], key=lambda e: e["s"])
    for a, b in zip(over, over[1:]):
        if a["e"] > b["s"] - 0.05:
            a["e"] = b["s"] - 0.05
    return sorted(evs, key=lambda e: e["s"]), notes


def camera_plan(workdir, cues, dur, words):
    """hard 'second camera' switches at jump-cut joins, so cuts look intentional"""
    joins = []
    lst = os.path.join(workdir, "segs.txt")
    if os.path.exists(lst):
        acc = 0.0
        for line in open(lst):
            pth = line.strip()[6:-1]
            if os.path.exists(pth):
                acc += probe(pth)[3]
                joins.append(acc)
    if not joins:
        joins = [w[1] for i, w in enumerate(words) if i and w[1] - words[i - 1][2] > 0.25]
    cmin, cmax = cues.get("cam_min", 4.0), cues.get("cam_max", 11.0)
    starts = [w[1] for w in words]
    sw, last = [0.0], 0.0
    cand = sorted(set(round(j, 3) for j in joins if 0.5 < j < dur - 1.0))
    for j in cand:
        if j - last >= cmin:
            sw.append(j); last = j
        while True:
            nxt = [s for s in starts if last + cmax <= s < (j if j > last + cmax else last + cmax + 3)]
            if j - last > cmax and nxt:
                sw.append(nxt[0]); last = nxt[0]
            else:
                break
    return sw


def render(a, still_t=None, still_out=None):
    tr = json.load(open(os.path.join(a.workdir, "transcript.json")))
    cues = json.load(open(a.cues))
    words = [list(w) for w in tr["words"] if re.search(r"\w", w[0])]
    fixes = {norm(k): v for k, v in cues.get("word_fixes", {}).items()}
    for w in words:
        if norm(w[0]) in fixes:
            w[0] = fixes[norm(w[0])]
    trimmed = os.path.join(a.workdir, "trimmed.mp4")
    W0, H0, fps, dur = probe(trimmed)
    vf = []
    crop = cues.get("crop")                       # cut a 9:16 reel from 16:9 footage
    if crop and W0 > H0:
        cw = int(H0 * 9 / 16) // 2 * 2
        cx = int((W0 - cw) * crop.get("x", 0.5))
        vf.append(f"crop={cw}:{H0}:{cx}:0,scale=1080:1920:flags=lanczos")
        W, H = 1080, 1920
    else:
        W, H = W0, H0
    if cues.get("grade", "default"):
        g = cues.get("grade", "default")
        vf.append("eq=contrast=1.1:saturation=0.8:gamma=0.92:brightness=-0.025,colorbalance=rs=0.03:gs=0.0:bs=-0.03:rh=0.02:bh=-0.02" if g == "default" else g)
    st = Style(W, H, cues)
    U = st.U
    evs, notes = build_timeline(a.workdir, cues, W, H, dur, words)
    for e in evs:
        print(f"  {e['type']:9s} {e['s']:7.2f} -> {e['e']:7.2f}  {e.get('text', e.get('title', e.get('kind', '')))[:50]}")
    sw = camera_plan(a.workdir, cues, dur, words)
    close = cues.get("close", 1.18)
    fx, fy = cues.get("face_x", 0.5), cues.get("face_y", 0.38)
    drift = cues.get("drift", 0.025)

    def cam(t):
        i = max(k for k, s in enumerate(sw) if s <= t)
        nxt = sw[i + 1] if i + 1 < len(sw) else dur
        z = close if i % 2 else 1.0
        return z * (1 + drift * (t - sw[i]) / max(1.0, nxt - sw[i]))

    caps = []
    if cues.get("captions", H > W):
        hide = set()
        chunks = make_chunks([w for w in words], cues.get("max_words", 3), max_chars=cues.get("max_chars", 18))
        for ci, c in enumerate(chunks):
            end = min(c[-1][2] + 0.25, chunks[ci + 1][0][1] if ci + 1 < len(chunks) else dur)
            caps.append((c[0][1], end, c))
    if cues.get("vignette", 0.5):
        vf.append(f"vignette=angle={0.35 + 0.5 * cues.get('vignette', 0.5):.3f}")
    SH = int(H * 0.42)
    scrim_rows = (185 * (np.arange(SH) / SH) ** 1.6).astype(np.uint16)

    def scrim(fr, alpha):
        if alpha <= 0.01:
            return
        m = (256 - ((scrim_rows * int(alpha * 256)) >> 8))[:, None, None]
        fr[H - SH:] = ((fr[H - SH:].astype(np.uint16) * m) >> 8).astype(np.uint8)
    hl_y = H * (0.66 if H > W else 0.80)
    cap_y = H * cues.get("caption_y", 0.70)

    readers = {}

    def cutaway_frame(e, t, fr_cur):
        if e.get("video"):
            r = readers.get(id(e))
            if r is None:
                cmd = ["ffmpeg", "-v", "error", "-ss", str(e.get("ss", 0)), "-i", e["video"], "-vf",
                       f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
                r = readers[id(e)] = [subprocess.Popen(cmd, stdout=subprocess.PIPE), None]
            buf = r[0].stdout.read(W * H * 3)
            if len(buf) == W * H * 3:
                r[1] = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
            img = r[1] if r[1] is not None else fr_cur
        else:
            key = ("cut", e["image"])
            if key not in st.cache:
                st.cache[key] = load_rgb(e["image"])
            k = (t - e["s"]) / max(0.1, e["e"] - e["s"])
            sc = 1.0 + e.get("push", 0.08) * k
            img = np.asarray(cover(st.cache[key], W, H, sc, e.get("cx", 0.5), e.get("cy", 0.5))).copy()
        if e.get("bw"):
            img = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB)
        return (img.astype(np.float32) * e.get("dim", 0.9)).astype(np.uint8)

    def compose(fr, t):
        z = cam(t)
        full = next((e for e in evs if e["type"] in FULL and e["s"] <= t < e["e"]), None)
        if z > 1.0005:
            x0 = min(max(0.0, W * fx - W / (2 * z)), W - W / z)
            y0 = min(max(0.0, H * fy - H / (2 * z)), H - H / z)
            M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if full is not None:
            p = (t - full["s"]) / max(0.1, full["e"] - full["s"])
            ent = smooth((t - full["s"]) / 0.14)
            ty = full["type"]
            if ty == "cutaway":
                base = cutaway_frame(full, t, fr)
            elif ty == "receipt" and full.get("backdrop", "blur") == "blur":
                small = cv2.resize(fr, (W // 10, H // 10), interpolation=cv2.INTER_AREA)
                base = (cv2.resize(cv2.GaussianBlur(small, (0, 0), 3), (W, H)).astype(np.float32) * 0.32).astype(np.uint8)
            else:
                base = st.bg.copy()
            if ty == "chapter":
                im = st.chapter(full, p)
            elif ty == "receipt":
                im = st.receipt(full, p)
            elif ty == "bars":
                im = st.bars(full, p)
            elif ty == "steps":
                im = st.steps(full, p)
            elif ty == "versus":
                im = st.versus(full, p)
            else:
                im = None
            if im is not None:
                push = 1.0 + (0.04 if ty == "receipt" else 0.015) * p + 0.03 * (1 - ent)
                q = round(push, 3)
                if abs(q - 1.0) > 0.001:
                    k2 = ("sc", id(im), q)
                    im = im.resize((int(im.size[0] * q), int(im.size[1] * q)), Image.BILINEAR)
                cy = H * (0.47 if ty != "chapter" else 0.5)
                blend(base, im, (W - im.size[0]) / 2, cy - im.size[1] / 2)
            fr = (base.astype(np.float32) * ent + fr.astype(np.float32) * (1 - ent)).astype(np.uint8) if ent < 1 else base
        else:
            for e in evs:
                if e["type"] == "pip" and e["s"] <= t < e["e"]:
                    im = st.pip(e)
                    a_in = ease_out((t - e["s"]) / 0.3)
                    a_out = smooth((e["e"] - t) / 0.2)
                    px = W * (0.55 if H > W else 0.64) + (1 - a_in) * 140 * U
                    py = H * (0.47 if H > W else 0.10)
                    blend(fr, im, e.get("x", px / W) * W if "x" in e else px, e.get("y", py / H) * H if "y" in e else py, min(a_in, a_out))
        over = next((e for e in evs if e["type"] in ("headline", "hook") and e["s"] <= t < e["e"]), None)
        if over is not None and not (full is not None and full["type"] in ("chapter", "bars", "steps", "versus", "receipt")):
            d_ = over["e"] - over["s"]
            p = (t - over["s"]) / max(0.1, over.get("reveal_time", min(1.2, d_ * 0.5)))
            h = dict(over)
            if over["type"] == "hook":
                h.setdefault("scale", 1.35)
                h.setdefault("reveal", False)
            im = st.headline(h, min(1.0, p))
            a_in = 1.0 if over["s"] < 0.05 else smooth((t - over["s"]) / 0.12)   # frame 0 must show the hook
            a_out = smooth((over["e"] - t) / 0.15)
            scrim(fr, min(a_in, a_out))
            y = (hl_y if over["type"] != "hook" else H * (0.62 if H > W else 0.74)) - im.size[1] / 2 + (1 - a_in) * 14 * U
            blend(fr, im, 0, y, min(a_in, a_out))
        elif caps and full is None:
            for s, e_, c in caps:
                if s <= t < e_:
                    cur = max([i for i, w in enumerate(c) if w[1] <= t] or [0])
                    im = st.caption(c, cur)
                    scrim(fr, 0.8)
                    blend(fr, im, 0, cap_y - im.size[1] / 2)
                    break
        return fr

    dcmd = ["ffmpeg", "-v", "error"]
    if still_t is not None:
        dcmd += ["-ss", f"{still_t:.3f}"]
    dcmd += ["-i", trimmed]
    if vf:
        dcmd += ["-vf", ",".join(vf)]
    if still_t is not None:
        dcmd += ["-frames:v", "1"]
    dec = subprocess.Popen(dcmd + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    if still_t is not None:
        fr = np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).copy()
        dec.wait()
        Image.fromarray(compose(fr, still_t)).save(still_out)
        for m in notes:
            print("NOTE:", m)
        return
    tmp = a.output + ".tmp.mp4"
    grain = cues.get("grain", 0)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", f"{fps:.3f}", "-i", "-", "-i", trimmed, "-map", "0:v", "-map", "1:a",
                            "-vf", f"noise=alls={grain}:allf=t" if grain else "null",
                            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], stdin=subprocess.PIPE)
    n, fsz = 0, W * H * 3
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        t = n / fps
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        enc.stdin.write(compose(fr, t).tobytes())
        n += 1
        if n % 300 == 0:
            print(f"  {t:6.1f}s / {dur:.1f}s", flush=True)
    enc.stdin.close(); enc.wait(); dec.wait()
    for r in readers.values():
        r[0].kill()
    shutil.move(tmp, a.output)
    print(f"Rendered {a.output}: {n / fps:.1f}s {W}x{H}")
    for m in notes:
        print("NOTE:", m)


# ------------------------------------------------------------------ finish: end card + music
def finish(a):
    W, H, fps, D = probe(a.input)
    st = Style(W, H, {})
    T = a.end_dur or (5.0 if H > W else 7.0)
    end = a.output + ".end.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                            "-i", "-", "-vf", "noise=alls=6:allf=t", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                            "-pix_fmt", "yuv420p", end], stdin=subprocess.PIPE)
    for i in range(int(T * 30)):
        enc.stdin.write(st.endcard(a.logo, i / 30, T, subscribe=W > H).tobytes())
    enc.stdin.close(); enc.wait()

    def meas(p, extra=None):
        cmd = ["ffmpeg", "-hide_banner"] + (extra or []) + ["-i", p, "-af", "ebur128", "-f", "null", "-"]
        r = subprocess.run(cmd, capture_output=True, text=True).stderr
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    TOT = D + T - 0.8
    vg = -16 - meas(a.input)
    inputs = ["-i", a.input, "-i", end]
    if a.music:
        mg = a.bed - meas(a.music, ["-ss", str(a.music_ss)])
        inputs += ["-ss", str(a.music_ss), "-stream_loop", "-1", "-i", a.music]
        audio = (f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOT},asetpts=PTS-STARTPTS,volume={mg:.2f}dB,afade=t=in:d=0.6[m];"
                 f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={vg:.2f}dB,apad=whole_dur={TOT}[vo];"
                 f"[vo][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89:level=false,afade=t=out:st={TOT - 3.5}:d=3.5[a]")
    else:
        audio = f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={vg:.2f}dB,apad=whole_dur={TOT},afade=t=out:st={TOT - 2}:d=2[a]"
    fc = (f"[0:v]tpad=stop_mode=clone:stop_duration={T},setsar=1,fps=30[v0];"
          f"[1:v]format=yuva420p,fade=t=in:st=0:d=0.8:alpha=1,setpts=PTS-STARTPTS+{D - 0.8}/TB[e];"
          f"[v0][e]overlay=eof_action=pass:format=auto,format=yuv420p[v];" + audio)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{TOT:.3f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", a.output], check=True)
    os.remove(end)
    print(f"Finished {a.output}: {TOT:.1f}s, voice {vg:+.1f} dB" + (f", music bed {a.bed} LUFS" if a.music else ", no music"))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("render"); r.add_argument("workdir"); r.add_argument("cues"); r.add_argument("output")
    s = sp.add_parser("still"); s.add_argument("workdir"); s.add_argument("cues"); s.add_argument("t", type=float); s.add_argument("output")
    f = sp.add_parser("finish"); f.add_argument("input"); f.add_argument("output")
    f.add_argument("--music"); f.add_argument("--logo", required=True); f.add_argument("--music-ss", type=float, default=0.0)
    f.add_argument("--bed", type=float, default=-22.0); f.add_argument("--end-dur", type=float)
    a = p.parse_args()
    if a.cmd == "render":
        render(a)
    elif a.cmd == "still":
        render(a, a.t, a.output)
    else:
        finish(a)
```
``````

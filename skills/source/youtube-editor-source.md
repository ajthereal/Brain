---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the youtube-editor skill instructions"
aliases: []
links: ["[[youtube-editor]]"]
---
# Youtube editor (source backup)

> Verbatim backup of the youtube-editor skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "youtube-editor"
description: "Edit AJ's long-form 16:9 YouTube videos from raw footage in Drive: cut retakes, split-screen fact cards, chapters, intro bumper, logo ending, music, thumbnails. Use when he sends or uploads a YouTube video."
---

# YouTube editor (AJ, long-form 16:9)

AJ records a horizontal talking-head video from a teleprompter script, drops it in Drive "Reels Assets" > Projects > <video name>, and wants a finished YouTube edit plus thumbnails. He does no setup. This skill reuses the reels-editor engine for transcription and builds the rest here. Approved on "Lemak Kamu Keluar Lewat Mana" (Nov 2026, version 5).

Keep replies short, in his Indonesian/English mix: what changed, length, anything to check. Send the mp4 with SendUserFile (display attach) and the thumbnails (display render).

## Approved style (A + C mix)

- **A, Cloudlight Lab** (base): pale blue #F5F8FD, ink #13203A, orange #F2701D, Jost + Instrument Serif Italic for emphasis, DM Mono for labels and sources. Used for lower third, chapters, chips (Istilah, Tip), data cards.
- **C, Studio Night** (accent, 2 to 3 moments per video): navy gradient #2a4180 to #152349, peach #FFB078, Playfair Italic + tracked Jost caps. Used for the opening title, the one hero fact, the CTA, the bumper and the end card.
- **Never a full-screen opaque card.** Facts go in a **split screen** like thumbnail A: the video slides left 420 px (he stays visible on the left), a panel slides in from the right (x 1000 to 1920, orange or peach edge stripe). 4 to 5.5 s each.
- **Chapters** are translucent (he is visible behind) and short: 1.9 s.
- **Jump cuts** get a 0.2 s dissolve. **Zoom** is a slow eased push (1.08, every ~9 s), never hard, and is off during split screens.
- **Intro**: title card over the hook from frame 0 (no empty start), then a 2.6 s navy logo **bumper** right after the hook, before "Halo, aku AJ".
- **Ending**: after the last word, hold 1.2 s, fade over 1.2 s into a 7 s navy logo end card, music keeps playing, everything fades out over the last 5 s (picture to black over 2 s). Never cut straight to a frozen frame.
- No sound effects. No captions burned in (YouTube CC).
- Thumbnails: always deliver both A (face left, light panel right) and C (face right, navy gradient left), from his most expressive frame.

## Copy rules

On-screen text is short Indonesian with the English terms he uses (body age, fat loss). Facts must come from real sources: check them with web search, put the source (journal, year, citation) on the card, and quote at most a short title. He is "Coach fat loss" in the lower third; in any public copy he is "Distributor Nu Skin Resmi", product written ageLOC® TRME®. No MLM jargon, no income or cure claims. Run aj-voice-check on titles, chips and CTA.

When writing a script for him: 3 to 5 min, aku/kamu, his slang, `[ direction ]` lines for the teleprompter (also used as B-roll notes), a hook question, intro line "Halo, aku AJ...", one personal-story direction line, CTA to the free body age link in the description, sign-off "Sampe ketemu di video berikutnya. Bye bye, my name is AJ, your fat loss coach." Save the script as `script.txt` for alignment.

## Workflow

1. **Find the video**: `search_files` with `parentId = '<project folder id>'`. Projects folder id `1qNE8fqAlB563mmzzDwCbsnDkOBab6DRM`; Reels Assets `1u5XvltC-YnxOfiXwwXDi-8getBm-JTRG` (Musik `1GFSs_KQsZUqKCrMhpEz2DGqXIe0vQMIM`, Logo dan Brand `1O9I0GcWXa4jx7v2hjObaQrOtj3WrOadX`). If the folder is empty the upload is still running: say so plainly.
2. **Download** (see below), set up tools, prep.
3. **Transcribe** with the script, then **clean retakes** and confirm the sign-off.
4. Write **content.py** (cards) and **cues.json**, render graphics, build bumper and end card.
5. **Render**, **mix** with music and ending, **verify**, deliver.
6. Task list for him: prep, graphics, render, check. Run long steps with `run_in_background` and wait on the notification.

## Download from Drive (files over 10 MB)

The Drive connector downloads only up to 10 MB, and the workspace reaches `drive.usercontent.google.com` (AJ allowed it). Never change sharing on his original:

1. `copy_file` the video to a temp copy titled "TEMP-claude-download (will be trashed)".
2. `share_file` the copy with `permissionId: "anyoneWithLink"`, role reader.
3. `curl -sSL --max-time 500 -o raw.mp4 "https://drive.usercontent.google.com/download?id=<COPY_ID>&export=download&confirm=t"`
4. `trash_file` the copy right away, and tell him the original stayed private.

Small assets (music under 10 MB, logos) come through `download_file_content`; the result lands in a tool-results JSON file: `json.load(...)['content']`, base64-decode. Logos: white `1Nlb04n6lcMcvreQjs3E4DoIC57rmzRbG` → `/tmp/yt/assets/logo_white.png`, navy `1ItnJpgow7_MfKDoMYxMPR2oselegirjH` → `logo_navy.png`. Music "quiet-pages 2" `1YC1dFC7oJDtEm95OUJGyF1_lApdXkled` (approved for YouTube).

## Setup

```bash
mkdir -p /tmp/yt/fonts /tmp/yt/assets /tmp/reels/asr && cd /tmp/reels/asr
curl -sSL -o s.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/v1.12.40/sherpa-onnx-v1.12.40-linux-x64-shared.tar.bz2 && tar xjf s.tar.bz2
curl -sSL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf m.tar.bz2
cd /tmp/yt && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google/fonts gfonts && cd gfonts
git sparse-checkout set ofl/jost ofl/playfairdisplay ofl/instrumentserif ofl/dmmono
cp "ofl/jost/Jost[wght].ttf" ../fonts/Jost.ttf; cp ofl/playfairdisplay/PlayfairDisplay-Italic*.ttf ../fonts/PlayfairItalic.ttf
cp ofl/instrumentserif/InstrumentSerif-Italic.ttf ofl/dmmono/DMMono-Medium.ttf ../fonts/
```

Engine: extract the reels-editor engine and patch its trim step. The original concat filter graph is killed for out-of-memory on long 1080p videos (40+ segments), so segments are cut one by one and joined:

```bash
python3 - <<'EOF'
s=open('/mnt/skills/plugins/reels-editor/SKILL.md').read()
F='`'*3; code=s[s.index('## Engine: /tmp/reels/reels_edit.py'):].split(F+'python\n',1)[1].split('\n'+F,1)[0]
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

Save `ytgfx.py`, `brandclip.py` and `ytrender.py` (below) in `/tmp/yt`. Needs ffmpeg, numpy, cv2, Pillow, Playwright (all preinstalled).

## Prep and transcribe

```bash
cd /tmp/yt && ffmpeg -v error -y -i raw.mp4 -vf "scale=1920:1080" -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k prep.mp4
ASR_DIR=/tmp/reels/asr python3 /tmp/reels/reels_edit.py transcribe prep.mp4 work --lang id --script script.txt
```

iPhone HEVC with rotation metadata autorotates; check a frame. Prep takes about 1.5x real time on 2 CPUs; transcription about 3 min for 4 min of footage.

## Cleaning retakes (do this carefully)

Silence trimming keeps every take he repeats. Build a segment table on the trimmed timeline (cumulative `vseg*.mp4` durations, with the words whose start falls in each) and look for repeated sentences, stumbles and "(suara ...)" noise. Word times inside a segment are estimates, so confirm every cut point:

- Measure RMS in 0.1 s windows around it (`tr.wav` from `work/trimmed.mp4`); cut in a dip below about -45 dB.
- Re-transcribe short clips (`sherpa-onnx-offline` on a 2 to 4 s wav) on both sides to see exactly which words are in or out.
- Keep the **last** clean take of a repeated line.
- **Never drop a closing phrase as a Whisper hallucination before re-transcribing the tail of `prep.mp4` with `--whisper-language=en`.** "your Fatal" was really "your fat loss coach" and got cut once. End the keep range at the segment end, not inside the sign-off.

Then build `work2/`: encode each keep range from `work/trimmed.mp4` (30 ms audio fades at the joins), concat, remap `transcript.json` words, and write `cuts.json` = every join plus every original segment boundary inside the kept ranges (for the dissolves). Then build `work3/`: split at the start of the intro line (the segment boundary before "Halo"), insert `brandclip.py ... bumper`, concat, shift words and cuts after it by 2.6 s, and add both bumper edges to `cuts.json`.

Encode joined pieces with the same settings (`-r 30 -ar 48000 aac 192k`) so the concat demuxer with `-c copy` stays in sync.

## B-roll and photos

Stock photos AJ saved from Unsplash are in Drive Reels Assets > B-roll > Backgrounds (id `1cKaZXf5pS5i1CYUnPYSDxB1Fv2ZzlB0E`); his own photos and clips (before/after, Omron screen, workout, chat screenshots) are in B-roll > Personal (id `1xVjHS0y6ci509JnhWLKLRoDete-4gQQX`). Filenames are random: download each and look at it. Use them inside split cards (photo on the card half) or as short full-frame cutaways of 2 to 3 s, never covering him for long. The script's "Visual & B-roll" section in Notion (Content Masterplan > Pipeline) lists what each video needs; his checklist is https://claude.ai/artifact/VraQtRpQ5NLWVVAWhyeKfp. Blur names in chat screenshots.

**Missing images: source them yourself, free first, and never ask AJ for photos.** His Canva AI quota is almost used up. Fill each beat in this order and stop at the first step that covers it (a text card or chip beats spending anything):
1. **Drive library** (above).
2. **Unsplash (free, connector).** `mcp__Unsplash__search_photos`, short English query, `plus: "none"` (never Unsplash+), `orientation` landscape. Look, pick, `mcp__Unsplash__download_asset` with the `id`, then `curl -sSL -o <path>.jpg "<url>&w=1920"`. Needs `images.unsplash.com` and `unsplash.com` in claude.ai allowed domains and a confirmed Unsplash email; if blocked, say so in one line and go to step 3.
3. **invideo stock.** Only when `mcp__invideo_Editor__current_user` shows `credits_remaining` > 0 (searching is free, placing costs a little): `new_project`, `register`, `search_library` (`stock_image` / `stock_video`), `add_media`, `export`, `read` the card, curl the file once (name the host to AJ if blocked). With 0 credits skip (Nov 2026: 0).
4. **Canva AI (last resort, max 2 images per video).** Only when nothing above covers it: `mcp__Canva__generate-image` (realistic photo, no text, logos or real people's faces; `LANDSCAPE_16_9`), poll `get-generate-image-job`, then `create-design` (format "Presentation (16:9)") with the media id as `references`, one photo per page, full-bleed, and `export-design` as jpg width 1920 for the full-size file (the generate result is only a preview). If the quota is used up or it fails, say so in one line, use a text card for that beat and carry on.

Never use random web images. After the video, upload each new image to Drive B-roll > Backgrounds named by what it shows, and say in the delivery line where the pictures came from.

## Graphics

Write `content.py` for the video and render: `FONT_DIR=/tmp/yt/fonts ASSET_DIR=/tmp/yt/assets python3 ytgfx.py content.py gfx`. Grab the thumbnail frame first (his most expressive moment, often the hook gesture): `ffmpeg -ss T -i raw.mp4 -frames:v 1 -vf "eq=gamma=1.05:saturation=1.08" /tmp/yt/assets/thumbframe.png`. Typical set: title, lower_third, one chapter per section (3 to 5), split cards for each cited fact (one of them split_navy hero), chips for terms and tips, cta, both thumbnails, brand_cards(). Composite a few PNGs on a real frame (split ones on the frame shifted left 420 px) and look before rendering.

Example `content.py` (the approved video):

```python
CARDS = {
 "title": title("Lemak kamu", "keluar lewat", "mana?"),
 "lower_third": lower_third(),
 "c1": chapter(1, 4, f'Lemak kamu {em("pergi ke mana?")}'),
 "c2": chapter(2, 4, f'Kenapa gak {em("napas cepet")} aja?'),
 "s_bmj": split_light(f'''<div class="pill">British Medical Journal · 2014</div>
   <div class="ink" style="font:500 60px/1.15 Jost;margin-top:48px">"When somebody loses weight,</div><div class="serif or" style="font-size:78px;line-height:1.1">where does the fat go?"</div>
   <div class="card" style="padding:24px 34px;margin-top:56px;display:inline-block"><div class="ink" style="font:600 38px Jost">Ruben Meerman</div><div class="mono" style="font-size:19px;color:#4A6BB0;margin-top:4px">Fisikawan</div></div>'''),
 "s_hero": split_navy(hero("Dari 10 kg lemak", "8,4 kg", "keluar lewat napas", "Meerman &amp; Brown, BMJ 2014")),
 "s_2011": split_light('<div class="pill">J Strength Cond Res · 2011</div>' + stat_cards([("24","orang"),("6","minggu latihan perut")], "Lemak perut", "gak berubah dibanding yang gak latihan") + cite("Vispute et al. · 2011;25(9):2559–64")),
 "term_hiper": chip("Istilah", f'Hiperventilasi {em("= napas kecepetan")}'),
 "cta": cta('Mau tau <span class="peach">body age</span> kamu?', "Link di deskripsi"),
 "thumb_A": thumb_A("LEMAK KAMU", "keluar lewat", "NAPAS?", "8,4 dari 10 kg"),
 "thumb_C": thumb_C("Lemak kamu", "keluar lewat", "napas?"),
 **brand_cards(),
}
```

Bumper and end card: `python3 brandclip.py gfx bumper work2/bumper.mp4` and `python3 brandclip.py gfx endcard work3/endcard.mp4`.

## cues.json

```json
{"grade": "eq=gamma=1.04:contrast=1.03:saturation=1.05,unsharp=5:5:0.3",
 "zoom": 1.08, "zoom_every": 9, "zoom_dur": 1.4, "zoom_center_y": 0.33, "dissolve": 0.2, "split_shift": 420,
 "events": [
  {"img": "title", "t": 0.0, "dur": 3.6},
  {"img": "lower_third", "on": "aku AJ", "offset": -0.6, "dur": 4.5},
  {"img": "c1", "on": "Tahun 2014", "offset": -0.4, "dur": 1.9, "full": true},
  {"img": "s_bmj", "on": "Yang nulis", "offset": -0.2, "dur": 5.5, "split": true},
  {"img": "s_hero", "on": "kira-kira 8,4", "offset": -0.3, "dur": 4.0, "split": true},
  {"img": "term_hiper", "on": "hiperventilasi", "offset": -0.3, "dur": 4.0},
  {"img": "c4", "t": 127.8, "dur": 1.9, "full": true},
  {"img": "cta", "on": "mau tahu", "offset": -0.6, "dur": 5.5}]}
```

`on` finds the phrase in the transcript after the previous event; `t` is seconds on the work3 timeline (use it when a phrase is ambiguous, e.g. "minggu" matched "6 minggu"). Check the printed event times against the transcript. The footage grade above suits his warm hotel-room light; sample a frame and adjust per shoot.

## Render, mix and ending

```bash
python3 ytrender.py work3 cues.json gfx out.mp4      # about real time
```

Music: no ducking, no loudnorm in the final pass (both made the bed pump "ilang muncul"). Fixed gains: voice to about -16 LUFS, music bed to -23 LUFS, measured with `ebur128` first. If the track starts sparse (quiet-pages 2 is near-silent for its first 20 s), start it from the fuller part (`-ss 20.5`). Output stereo 48 kHz (96 kHz mono came out once and is risky on iPhone).

```bash
meas(){ ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}'; }
V=$(meas out.mp4); M=$(meas music.mp3); VG=$(python3 -c "print(-16-($V))"); MG=$(python3 -c "print(-23-($M))")
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4); TOT=$(python3 -c "print($D+7.0)"); FO=$(python3 -c "print($TOT-5)")
ffmpeg -v error -y -i out.mp4 -i work3/endcard.mp4 -i music.mp3 -filter_complex "
[0:v]tpad=stop_mode=clone:stop_duration=8,setsar=1,fps=30[v0];
[1:v]format=yuva420p,fade=t=in:st=0:d=1.2:alpha=1,setpts=PTS-STARTPTS+$D/TB[e];
[v0][e]overlay=eof_action=pass:format=auto,format=yuv420p[v];
[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$TOT,asetpts=PTS-STARTPTS,volume=${MG}dB,afade=t=in:d=0.8[m];
[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=${VG}dB,apad=whole_dur=$TOT[vo];
[vo][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89:level=false,afade=t=out:st=$FO:d=5[a]" \
 -map "[v]" -map "[a]" -t $TOT -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart final.mp4
```

Use the overlay ending above, not `xfade`: xfade with a padded first input cut the end card after 1.2 s and left a frozen frame under the music.

## Verify before sending

- Video and audio stream durations match (`ffprobe -show_entries stream=codec_type,duration`).
- Frames at the title, bumper, lower third, every chapter, every split card (mid and edges), chips, CTA, the last word, end card and final second. Nothing covers his face; text is not clipped; split panels are solid.
- Audio: 50 ms RMS scan of the whole file shows no holes below -45 dB except deliberate ones (the bumper edge). Integrated about -16 LUFS, true peak under -0.5 dBFS.
- Re-transcribe the last 4.5 s: the full sign-off is there.
- Claude cannot listen; say so and invite him to ask for the music louder or softer.

Deliverables: `final.mp4` (attach), `thumb_A.png` and `thumb_C.png` (render). Offer the YouTube title, description with chapter timestamps and sources, in one line.

## ytgfx.py

```python
#!/usr/bin/env python3
"""ytgfx.py - render AJ's YouTube overlay graphics (style A Cloudlight Lab + C Studio Night) to 1920x1080 PNGs.

python3 ytgfx.py content.py OUTDIR
content.py defines CARDS = {"name": html_string, ...} built with the helper functions below
(import nothing; the helpers are injected). Fonts are read from FONT_DIR (default /tmp/yt/fonts),
logos from ASSET_DIR (default /tmp/yt/assets: logo_white.png, logo_navy.png), the face frame for
thumbnails from ASSET_DIR/thumbframe.png.
"""
import os, sys, asyncio
from playwright.async_api import async_playwright

FONT_DIR = os.path.abspath(os.environ.get("FONT_DIR", "/tmp/yt/fonts"))
ASSET_DIR = os.path.abspath(os.environ.get("ASSET_DIR", "/tmp/yt/assets"))
F, A = f"file://{FONT_DIR}", f"file://{ASSET_DIR}"

BASE = f"""
@font-face{{font-family:Jost;src:url('{F}/Jost.ttf');font-weight:100 900}}
@font-face{{font-family:Playfair;src:url('{F}/PlayfairItalic.ttf');font-style:italic;font-weight:400 900}}
@font-face{{font-family:InstrumentI;src:url('{F}/InstrumentSerif-Italic.ttf')}}
@font-face{{font-family:Mono;src:url('{F}/DMMono-Medium.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:transparent;font-family:Jost}}
.abs{{position:absolute}} .ink{{color:#13203A}} .or{{color:#F2701D}} .peach{{color:#FFB078}}
.mono{{font-family:Mono;letter-spacing:2px;text-transform:uppercase}}
.serif{{font-family:InstrumentI;font-weight:400}} .pf{{font-family:Playfair;font-style:italic}}
.trk{{font-family:Jost;font-weight:500;letter-spacing:10px;text-transform:uppercase}}
.sh{{text-shadow:0 6px 26px rgba(8,14,40,.55)}}
.grid{{position:absolute;inset:0;background:#F5F8FD;background-image:linear-gradient(#e3eaf5 1.5px,transparent 1.5px),linear-gradient(90deg,#e3eaf5 1.5px,transparent 1.5px);background-size:60px 60px}}
.card{{background:rgba(255,255,255,.95);border-radius:24px;box-shadow:0 20px 60px rgba(20,32,58,.20)}}
.pill{{display:inline-block;font-family:Mono;letter-spacing:2px;text-transform:uppercase;font-size:20px;color:#4A6BB0;background:#fff;border:2px solid #c9d6ee;border-radius:40px;padding:10px 22px}}
"""
X = 'left:1090px;width:760px'   # content box inside the right split panel


def em(text):            # orange serif-italic emphasis inside A copy
    return f'<span class="serif or">{text}</span>'


def lower_third(name="AJ Jonathan", role="Coach fat loss"):
    return f"""<div class="abs card" style="left:90px;bottom:96px;padding:30px 46px 30px 38px;display:flex;gap:26px;align-items:center">
 <div style="width:14px;height:78px;border-radius:7px;background:#F2701D"></div>
 <div><div class="ink" style="font:600 48px Jost">{name}</div><div class="mono" style="font-size:21px;color:#4A6BB0;margin-top:6px">{role}</div></div></div>"""


def chip(label, html):   # top-right card: "Istilah", "Tip 1" ... html may use em()
    return f"""<div class="abs card" style="right:90px;top:90px;padding:22px 34px;max-width:760px">
 <div class="mono" style="font-size:18px;color:#4A6BB0">{label}</div>
 <div class="ink" style="font:500 40px/1.25 Jost;margin-top:4px">{html}</div></div>"""


def chapter(n, total, title_html):   # translucent, he stays visible behind it
    segs = "".join(f'<div style="width:90px;height:7px;border-radius:4px;background:{"#F2701D" if i <= n else "rgba(255,255,255,.6)"}"></div>' for i in range(1, total + 1))
    return f"""<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(245,248,253,.78) 0%,rgba(245,248,253,.55) 60%,rgba(245,248,253,.35) 100%)"></div>
<div class="abs" style="left:0;right:0;top:390px;text-align:center"><div class="mono" style="font-size:24px;color:#2f4f96">Chapter {n:02d} / {total:02d}</div>
<div class="ink" style="font:500 92px/1.15 Jost;margin-top:24px;text-shadow:0 2px 30px rgba(255,255,255,.8)">{title_html.replace('class="serif or"', 'class="serif or" style="font-size:110px"')}</div>
<div style="display:flex;gap:12px;justify-content:center;margin-top:50px">{segs}</div></div>"""


def split_light(inner):  # style A right panel; inner is positioned inside X
    return ('<div class="abs" style="left:1000px;top:0;bottom:0;right:0;background:#F5F8FD"></div>'
            '<div class="abs" style="left:1000px;top:0;bottom:0;width:12px;background:#F2701D"></div>'
            f'<div class="abs" style="{X};top:180px">{inner}</div>')


def split_navy(inner):   # style C right panel, for the ONE hero fact per video
    return ('<div class="abs" style="left:1000px;top:0;bottom:0;right:0;background:linear-gradient(160deg,#2a4180,#152349)"></div>'
            '<div class="abs" style="left:1000px;top:0;bottom:0;width:12px;background:#FFB078"></div>'
            f'<div class="abs sh" style="{X};top:250px;text-align:center;color:#fff">{inner}</div>')


def hero(kicker, big, sub, source):   # inner for split_navy
    return f"""<div class="trk" style="font-size:26px;opacity:.85">{kicker}</div>
 <div class="pf peach" style="font-size:250px;font-weight:500;line-height:1.1">{big}</div>
 <div class="trk" style="font-size:32px;margin-top:30px">{sub}</div>
 <div style="width:80px;height:3px;background:#fff;opacity:.7;margin:46px auto 26px"></div>
 <div class="pf" style="font-size:28px;opacity:.85">{source}</div>"""


def stat_cards(stats, dark_title, dark_sub):  # [(number, label), ...] + dark verdict card
    cards = "".join(f'<div class="card" style="padding:30px 38px;flex:1"><div class="serif or" style="font-size:120px;line-height:1">{n}</div><div class="ink" style="font:500 32px Jost;margin-top:6px">{l}</div></div>' for n, l in stats)
    return (f'<div style="display:flex;gap:26px;margin-top:46px">{cards}</div>'
            f'<div class="card" style="padding:34px 40px;margin-top:26px;background:#13203A"><div class="serif" style="font-size:88px;line-height:1.05;color:#FFB078">{dark_title}</div>'
            f'<div style="font:500 34px Jost;margin-top:10px;color:#fff">{dark_sub}</div></div>')


def cite(text):
    return f'<div class="mono" style="font-size:18px;color:#7b8aa8;margin-top:36px">{text}</div>'


def title(line1, line2, accent):   # opening title over footage, left side (C)
    return f"""<div class="abs" style="left:0;top:0;bottom:0;width:1000px;background:linear-gradient(90deg,rgba(30,47,99,.85),rgba(30,47,99,.5) 55%,transparent)"></div>
<div class="abs sh" style="left:90px;top:300px;color:#fff"><div class="trk" style="font-size:40px;font-weight:600;letter-spacing:12px">{line1}</div>
<div class="pf" style="font-size:96px;font-weight:500;margin-top:8px">{line2}</div><div class="pf peach" style="font-size:160px;font-weight:600;line-height:1">{accent}</div></div>"""


def cta(kicker_html, button):   # C, bottom
    return f"""<div class="abs" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(transparent,rgba(30,47,99,.82))"></div>
<div class="abs sh" style="left:0;right:0;bottom:90px;text-align:center;color:#fff">
 <div class="pf" style="font-size:72px;font-weight:500">{kicker_html}</div>
 <div style="display:inline-block;margin-top:26px;border:3px solid rgba(255,255,255,.9);border-radius:60px;padding:18px 48px"><span class="trk peach" style="font-size:30px;font-weight:600">{button}</span></div></div>"""


def brand_cards(tagline="fat loss, pake science."):   # layers for bumper + end card
    return {
        "bump_bg": '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,#2a4180 0%,#1e2f63 55%,#152349 100%)"></div>',
        "bump_logo": f'<div class="abs" style="left:0;right:0;top:250px;text-align:center"><img src="{A}/logo_white.png" style="width:440px;height:440px"></div>',
        "bump_tag": f'<div class="abs" style="left:0;right:0;top:700px;text-align:center;color:#fff"><div class="trk" style="font-size:26px;opacity:.9">AJ Jonathan</div><div class="pf peach" style="font-size:44px;margin-top:12px">{tagline}</div></div>',
    }


def thumb_A(l1, l2, big, chip_text, face_x=-460):   # face left (frame shifted), light panel right
    return f"""<div class="abs" style="left:0;top:0;width:1000px;height:1080px;background:url('{A}/thumbframe.png') {face_x}px 0/1920px 1080px"></div>
<div class="abs" style="right:0;top:0;bottom:0;width:920px;background:#F5F8FD"></div><div class="abs" style="left:1000px;top:0;bottom:0;width:14px;background:#F2701D"></div>
<div class="abs" style="left:1080px;top:230px;width:820px"><div class="ink" style="font:800 100px/1 Jost;letter-spacing:-1px">{l1}</div>
<div class="serif ink" style="font-size:132px;line-height:1.05">{l2}</div><div style="font:800 166px/1 Jost;color:#F2701D;letter-spacing:-3px">{big}</div>
<div class="mono" style="display:inline-block;margin-top:40px;font-size:32px;color:#fff;background:#13203A;border-radius:14px;padding:14px 26px">{chip_text}</div></div>"""


def thumb_C(l1, l2, big, pos="380px -60px/2300px 1294px"):   # face right, navy gradient left
    return f"""<div class="abs" style="inset:0;background:url('{A}/thumbframe.png') {pos};background-color:#2a2420"></div>
<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(30,47,99,.95) 0%,rgba(30,47,99,.82) 42%,rgba(30,47,99,0) 66%)"></div>
<div class="abs sh" style="left:100px;top:220px;color:#fff"><div class="trk" style="font-size:58px;font-weight:600;letter-spacing:14px">{l1}</div>
<div class="pf" style="font-size:120px;font-weight:500;margin-top:10px">{l2}</div><div class="pf peach" style="font-size:280px;font-weight:600;line-height:1">{big}</div></div>"""


async def render(cards, out):
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 1920, "height": 1080})
        for name, html in cards.items():
            hp = os.path.join(out, name + ".html")
            open(hp, "w").write(f"<html><head><meta charset='utf-8'><style>{BASE}</style></head><body>{html}</body></html>")
            await pg.goto("file://" + hp)          # goto a file, never set_content: file:// fonts/images need it
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(200)
            await pg.screenshot(path=os.path.join(out, name + ".png"), omit_background=not name.startswith("thumb"))
        await br.close()


if __name__ == "__main__":
    ns = {k: v for k, v in globals().items() if callable(v) or k in ("A", "X")}
    exec(open(sys.argv[1]).read(), ns)
    asyncio.run(render(ns["CARDS"], sys.argv[2]))
    print("rendered", len(ns["CARDS"]), "cards")
```

## brandclip.py

```python
#!/usr/bin/env python3
"""brandclip.py - animated navy logo clip from bump_bg/bump_logo/bump_tag PNGs.

python3 brandclip.py GFXDIR bumper OUT.mp4   # 2.6 s, logo in + out, silent stereo audio (goes inside the edit)
python3 brandclip.py GFXDIR endcard OUT.mp4  # 7.0 s, logo in, holds, slow 2 s fade to black (video only)
"""
import sys, subprocess
import numpy as np
from PIL import Image

g, mode, out = sys.argv[1:4]
bg = np.asarray(Image.open(f"{g}/bump_bg.png").convert("RGB")).astype(np.float32)
logo = Image.open(f"{g}/bump_logo.png").convert("RGBA")
tag = np.asarray(Image.open(f"{g}/bump_tag.png").convert("RGBA")).astype(np.float32)
T = 2.6 if mode == "bumper" else 7.0
fps, N = 30, int(T * 30)
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-"]
if mode == "bumper":
    cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(T), "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)


def ss(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


for i in range(N):
    t = i / fps
    if mode == "bumper":
        a = ss((t - 0.15) / 0.7) * ss((T - t) / 0.4); sc = 0.94 + 0.06 * ss((t - 0.15) / 1.4)
        ta = ss((t - 0.7) / 0.6) * ss((T - t) / 0.4); master = 1.0
    else:
        a = ss((t - 0.6) / 1.2); sc = 0.95 + 0.05 * ss((t - 0.6) / 3.5)
        ta = ss((t - 1.4) / 1.0); master = ss((T - t) / 2.0)
    L = logo.resize((int(1920 * sc), int(1080 * sc)), Image.BICUBIC)
    c = Image.new("RGBA", (1920, 1080)); c.paste(L, ((1920 - L.size[0]) // 2, (1080 - L.size[1]) // 2 - int(40 * (1 - sc))))
    l = np.asarray(c).astype(np.float32)
    fr = bg * (1 - l[..., 3:] / 255 * a) + l[..., :3] * (l[..., 3:] / 255 * a)
    fr = fr * (1 - tag[..., 3:] / 255 * ta) + tag[..., :3] * (tag[..., 3:] / 255 * ta)
    p.stdin.write((fr * master).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print("ok", out)
```

## ytrender.py

```python
#!/usr/bin/env python3
"""ytrender.py - composite YouTube long-form edit (16:9) from a trimmed talking head + overlay PNGs.

python3 ytrender.py WORKDIR cues.json GFXDIR out.mp4
cues.json: {"grade": "...", "zoom": 1.08, "zoom_every": 8, "zoom_dur": 1.2, "zoom_center_y": 0.36,
            "events": [{"img": "ch1", "on": "phrase", "dur": 2.6, "full": true}, {"img": "...", "t": 12.3, ...}]}
"""
import sys, os, re, json, subprocess, shutil
import numpy as np, cv2
from PIL import Image

sys.path.insert(0, "/tmp/reels")
from reels_edit import probe, find_phrase


def load_png(path):
    im = np.asarray(Image.open(path).convert("RGBA"))
    a = im[..., 3]
    ys, xs = np.where(a > 0)
    if len(ys) == 0:
        return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = im[y0:y1, x0:x1]
    return dict(x=x0, y=y0, rgb=crop[..., :3].astype(np.float32), a=crop[..., 3:4].astype(np.float32) / 255.0)


def blend(fr, g, alpha, dy=0):
    h, w = g["a"].shape[:2]
    y = int(g["y"] + dy)
    H = fr.shape[0]
    if y < 0 or y + h > H:
        y = max(0, min(H - h, y))
    x = g["x"]; Wf = fr.shape[1]
    cw = min(w, Wf - x)
    if cw <= 0:
        return
    reg = fr[y:y + h, x:x + cw].astype(np.float32)
    a = g["a"][:, :cw] * alpha
    fr[y:y + h, x:x + cw] = (reg * (1 - a) + g["rgb"][:, :cw] * a).astype(np.uint8)


def main(workdir, cues_path, gfxdir, out):
    tr = json.load(open(os.path.join(workdir, "transcript.json")))
    words = [w for w in tr["words"] if re.search(r"\w", w[0])]
    cues = json.load(open(cues_path))
    trimmed = os.path.join(workdir, "trimmed.mp4")
    W, H, fps, dur = probe(trimmed)

    evs, notes, last = [], [], 0.0
    for e in cues["events"]:
        t = e.get("t")
        if t is None:
            t = find_phrase(words, e["on"], after=last - 0.01)
            if t is None:
                notes.append(f"'{e['img']}' skipped: phrase '{e['on']}' not found")
                continue
        t += e.get("offset", 0.0)
        g = load_png(os.path.join(gfxdir, e["img"] + ".png"))
        evs.append(dict(s=t, e=min(dur, t + e.get("dur", 3.0)), g=g, full=e.get("full", False) or e.get("split", False), split=e.get("split", False), name=e["img"]))
        last = t
        print(f"{e['img']:12s} {t:7.2f}s -> {t + e.get('dur', 3.0):7.2f}s")
    # zoom points at word starts, skipped while a full-screen card is up
    z_every, z_amt, z_dur = cues.get("zoom_every", 8), cues.get("zoom", 1.08), cues.get("zoom_dur", 1.2)
    cuts, lastcut = [0.0], 0.0
    for w in words:
        t = w[1]
        if t - lastcut >= z_every and dur - t > 2 and not any(v["full"] and v["s"] - 1 < t < v["e"] + 1 for v in evs):
            cuts.append(t); lastcut = t

    def zoom_at(t):
        idx = max(i for i, x in enumerate(cuts) if x <= t)
        cur = 1.0 if idx % 2 == 0 else z_amt
        if idx == 0:
            return cur
        prev = 1.0 if (idx - 1) % 2 == 0 else z_amt
        p = min(1.0, (t - cuts[idx]) / z_dur)
        p = p * p * p * (p * (p * 6 - 15) + 10)
        return prev + (cur - prev) * p

    dcmd = ["ffmpeg", "-v", "error", "-i", trimmed]
    if cues.get("grade"):
        dcmd += ["-vf", cues["grade"]]
    dec = subprocess.Popen(dcmd + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    tmp = out + ".tmp.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", f"{fps:.3f}", "-i", "-", "-i", trimmed, "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-shortest", tmp], stdin=subprocess.PIPE)
    cy = cues.get("zoom_center_y", 0.36)
    cutlist = json.load(open(os.path.join(workdir, "cuts.json"))) if os.path.exists(os.path.join(workdir, "cuts.json")) else []
    XD, SHIFT = cues.get("dissolve", 0.2), cues.get("split_shift", 420)
    prev_raw, hold, hold_t = None, None, -9
    ci = 0
    n, fsz = 0, W * H * 3
    FADE = 0.35
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        t = n / fps
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        while ci < len(cutlist) and t >= cutlist[ci]:
            hold, hold_t = prev_raw, cutlist[ci]; ci += 1
        raw = fr.copy()
        if hold is not None and hold_t <= t < hold_t + XD:
            k = (t - hold_t) / XD; k = k * k * (3 - 2 * k)
            fr = (hold.astype(np.float32) * (1 - k) + fr.astype(np.float32) * k).astype(np.uint8)
        prev_raw = raw
        sp = 0.0
        for v in evs:
            if v["split"] and v["s"] <= t < v["e"]:
                a_ = min(1.0, (t - v["s"]) / 0.5, (v["e"] - t) / 0.5); sp = max(sp, a_ * a_ * (3 - 2 * a_))
        z = zoom_at(t) * (1 - sp) + sp
        if z > 1.0005:
            x0 = (W - W / z) / 2
            y0 = min(max(0.0, H * cy - H / (2 * z)), H - H / z)
            M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if sp > 0.001:
            M = np.float32([[1, 0, -SHIFT * sp], [0, 1, 0]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        for v in evs:
            if v["s"] <= t < v["e"] and v["g"] is not None:
                F_ = 0.5 if v["split"] else FADE
                fin = min(1.0, (t - v["s"]) / F_)
                fout = min(1.0, (v["e"] - t) / F_)
                a = min(fin, fout)
                a = a * a * (3 - 2 * a)
                if v["split"]:
                    blend(fr, dict(v["g"], x=v["g"]["x"] + int((1 - a) * 160)), a) ; continue
                dy = 0 if v["full"] else (1 - min(1.0, (t - v["s"]) / 0.4)) * 24
                blend(fr, v["g"], a, dy)
        enc.stdin.write(fr.tobytes())
        n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    shutil.move(tmp, out)
    print(f"Rendered {out}: {n / fps:.1f}s")
    for m in notes:
        print("NOTE:", m)


if __name__ == "__main__":
    main(*sys.argv[1:5])
```
``````

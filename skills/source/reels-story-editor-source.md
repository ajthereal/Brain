---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the reels-story-editor skill instructions"
aliases: []
links: ["[[reels-story-editor]]"]
---
# Reels story editor (source backup)

> Verbatim backup of the reels-story-editor skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "reels-story-editor"
description: "AJ's only reels skill: every talking-head Reel/Short (story style like Grace's): fast B-roll cut-outs, editorial serif text, bilingual captions, his real photos, end card, cover, Metricool posting."
---

# Reels story editor (AJ, @ajjonathanong)

**AJ's only reels skill.** Since Nov 2026 he uses this look (modelled on @gracegumala's reels) for every talking-head Reel/Short, story, fact or news reaction. The old Style A/B skill (reels-editor) is retired; its stage 1 engine, grade and safe-zone notes now live here. He also calls it the "story" style, "kayak Grace", "kayak Ogilvy" or "B-roll tiap detik". He sends a raw talking-head video (script optional). You deliver one finished 9:16 mp4 (works for both IG and Shorts), plus the Instagram caption on request. He does no setup and gives no photos. **Make every video as cheaply as possible**: his Canva AI generations are nearly used up, so B-roll comes from the cheapest source that fits (see the B-roll cost ladder), and Canva AI is the last resort.

## Why this style works (from 4 reels by an ex-Ogilvy director, Nov 2026)

- **The picture changes every 2-3 s** (measured: one visual change per 1.9-3.2 s across 54-83 s reels). The voice is one long talking head; the eye never gets bored. Target for AJ: average shot 2.5-4 s, never more than ~5 s of plain talk.
- **Hook = headline + proof prop in the first frame.** A two-tier header (small label chip + big bold two-colour title) stays on for the whole hook (5-15 s). Frame 0 already shows it (AJ rule: no blank first frame).
- **She is cut out and placed inside the story**: B-roll band on top with her head popping over it, the scene full-screen with her small at the bottom ("reporter inset", often bottom-right), or the room behind her swapped (flag, newsroom). It feels like she is standing in each place.
- **Every noun gets a picture**: "Singapore" -> flag, "MRT" -> escalator, "scholarship" -> letter card, the person named -> his photo. Images are realistic (his own photos, Unsplash and stock first, AI only as a last resort), slow Ken Burns push.
- **Bilingual captions**: small, centred, line 1 what she says with the spoken word highlighted, line 2 the translation. Doubles the audience (ID + EN/SG) and keeps people reading.
- **Pattern breaks every 10-15 s**: a big word behind her head ("a culture"), a red X over a wrong guess, a white kinetic-text card for the key line, a flash or whip transition, a profile/screenshot sticker.
- **Ends with a comment question** ("Would you ...? Comment below") and a share line. Tight jump cuts, no pauses, ~3.6-3.8 words/s, loudness -14 LUFS.

What AJ keeps from his own system: his logo outro, music bed and loudness, Jost + Playfair, no SFX, copy rules. What he does NOT copy: her fuzzy-mic prop (optional), her exact colours.

## AJ's approved look and rules (feedback on "Why I do this", 27 Nov 2026)

The engine below already has these built in; keep them, don't fall back to the older loud look.

- **Typography is editorial, never casual.** Big words (`pops`) use `"style": "display"`: Playfair Display upright 600, or `"italic": true` for the emotional word, white, one accent colour soft orange `#FFB078`, small tracked-caps Jost kicker above. Header = tracked-caps label with thin rules, Playfair line 1, big Playfair italic line 2 in orange, soft dark gradient from the top. Text cards use `font: "display"` (Playfair), `"serif"` (Playfair italic) and `"caps"` (tracked Jost). Captions Jost 500 with the active word in `#FFB078`, translation in Playfair italic. **No** heavy yellow Jost 800 with thick outlines (he called it "terlalu casual"). Front display pops get a soft dark band behind them automatically so they read over the bright car window.
- **Picture bands fade into him.** `top` bands end in a gradient to opacity 0 (`band_fade` 0.40, `top_h` 0.48-0.50), like Grace's screenshots. Never a hard edge.
- **His real visuals beat stock.** His game = Legrand Legacy (cover in Drive B-roll > Personal, `legrand-legacy-game-cover_square.jpg`); his before/after (`Untitled design - 1.png`); friends'/clients' results as their real before/after photos (e.g. `friend-27kg-90days-before-after-H0-H90_square.jpg`). Square photos go in a composite portrait (blurred, darkened fill + the sharp square on it) used as `cutaway` or `full`, never cover-cropped. Stock (Unsplash) only for generic beats. He rejected generic controller/console stock for his game story.
- **Cut-outs must be clean.** Matte at full resolution (the engine default now: 1080x1920, `downsample` 0.25, about 0.3 s per frame, so ~12 min for 75 s; start it right after stage 1). The render tightens the edge (`matte_clean`, default on) so the bright window does not leave a halo. He called the old low-res matte "kepotong-potong, jelek". Cut-out always bottom-right.
- **Keep his sign-off.** The reel ends with his own "My name is AJ … bye bye" from the raw take, then the end card. If the sign-off sits far from the CTA in the raw, cut it in as its own piece (stage 1 `cut_segments`, then matte that piece and concat the alpha).
- **End card lasts.** Outro card ~6 s, music keeps playing after his voice and fades slowly: `OUT=6.5 FD=4.5` (now the mix.sh defaults). Never a hard music cut.
- **Music mood: positive and hopeful, not sad.** "A New Beginning" (Musik, `1EkoQfAGhUT3-xuW8PcqJd8Buiz_Mce03`) is approved for story reels; "wanderer" felt too sad. Claude cannot hear audio: pick by the track's name/description, check its loudness curve so it builds, say so honestly, and if he doubts a track offer a Suno prompt (instrumental, felt piano + warm strings, ~88 BPM, hopeful, builds to a lift, room for voiceover).
- **Numbers on screen must be his.** Confirm stated figures with him when audio and memory disagree (wife: −16 kg; him: −18 kg). Never put a number on screen that contradicts what he says in the audio: cut the spoken line instead.

## Workflow

1. **Assets**: raw video from Drive Reels Assets > Projects > <video title> (or chat). Read the script in Notion (Content Masterplan > Pipeline) if there is one. Music + logo from Drive (below).
1b. **Script first** (when he asks for it, or when the raw is a long unscripted take): transcribe, tell him in short what he said, then show the hook (first 3 s + frame-0 headline) and the keep/cut/reorder script with timings, and wait for "build it" before editing.
2. **Setup** (once per session) and **prep**.
3. **Stage 1 transcribe** with the stage 1 engine (`reels_edit.py`, at the end of this file), then `matte` in the background (about 3x real time).
4. **Plan shots** from the transcript: one beat per 2.5-4 s (see Shot planning). Write `cues.json` without translations.
5. **B-roll**: follow the cost ladder (Drive library, then Unsplash, then invideo stock, then Canva AI). Download, LOOK at every one, and save every new image to the Drive library so the next video reuses it.
6. **Translations**: `chunks`, then put the translation of each chunk into `translations`.
7. **Preview frames** (`--frames`), fix, then full **render** (~2x real time), **mix** music + outro.
8. **Verify** frames of the final file, deliver with SendUserFile in one or two lines.
9. **Cover + captions** when asked (see Cover and Publishing below), then schedule through Metricool only after he says to post.

Use a task list. Run matte and render with `run_in_background` and wait for the notification.

## Setup

```bash
mkdir -p /tmp/reels/asr /tmp/reels/fonts /tmp/reels/broll /tmp/reels/logo /tmp/reels/music && cd /tmp/reels/asr
curl -sSL -o s.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/v1.12.40/sherpa-onnx-v1.12.40-linux-x64-shared.tar.bz2 && tar xjf s.tar.bz2
curl -sSL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf m.tar.bz2
curl -sSL -o /tmp/reels/rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
cd /tmp/reels && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google/fonts gfonts && cd gfonts
git sparse-checkout set ofl/jost ofl/playfairdisplay
cp "ofl/jost/Jost[wght].ttf" /tmp/reels/fonts/Jost.ttf
cp "ofl/playfairdisplay/PlayfairDisplay-Italic[wght].ttf" /tmp/reels/fonts/PlayfairItalic.ttf
cp "ofl/playfairdisplay/PlayfairDisplay[wght].ttf" /tmp/reels/fonts/Playfair.ttf
python3 -c "import onnxruntime, cv2, numpy, PIL"   # if onnxruntime is missing: pip install --break-system-packages onnxruntime
```

If the git clone of fonts fails, call `mcp__claude-code-remote__add_repo` (owner `google`, repo `fonts`) and retry. Then extract both engines from the skill files on disk (both engines are at the end of this file):

```bash
python3 - <<'PY'
import glob
F = '`' * 3
def grab(skill, marker, out):
    paths = glob.glob(f'/mnt/skills/*/{skill}/SKILL.md') + glob.glob(f'/root/.claude/skills/**/{skill}/SKILL.md', recursive=True)
    s = open(paths[0]).read()
    code = s[s.rindex(marker):].split(F + 'python\n', 1)[1].split('\n' + F, 1)[0]
    open(out, 'w').write(code); print(out, len(code.splitlines()), 'lines from', paths[0])
grab('reels-story-editor', '## Engine: /tmp/reels/reels_edit.py', '/tmp/reels/reels_edit.py')
grab('reels-story-editor', '## Engine: /tmp/reels/story_edit.py', '/tmp/reels/story_edit.py')
PY
```

(If a path is not found, `find / -name SKILL.md -path '*reels*' 2>/dev/null`.) Save the mix script below as `/tmp/reels/mix.sh` (`chmod +x`).

## Footage, prep, stage 1, matte

Large Drive videos: the connector downloads only up to 10 MB (and `create_file` uploads from here also fail for big videos, so finished reels go to Metricool via the GitHub host in Publishing). `copy_file` the video titled "TEMP-claude-download (will be trashed)", `share_file` the copy (`permissionId: anyoneWithLink`, reader), `curl -sSL --max-time 550 -o raw.mov "https://drive.usercontent.google.com/download?id=<COPY_ID>&export=download&confirm=t"`, then `trash_file` the copy right away. His original stays private. If the copy is refused, ask him before sharing the original with `anyoneWithLink`; the connector cannot remove that sharing again, so remind him to set it back to Restricted.

```bash
cd /tmp/reels/<slug>
ffmpeg -y -i raw.mov -vf "scale=1080:1920" -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k prep.mp4
export ASR_DIR=/tmp/reels/asr
python3 /tmp/reels/reels_edit.py transcribe prep.mp4 work --lang id [--script script.txt]
python3 /tmp/reels/story_edit.py matte work        # background, full res (~0.3 s/frame); writes work/alpha.mkv
```

Horizontal footage: crop to 9:16 around his face first (`crop=ih*9/16:ih:X:0,scale=1080:1920`). Read the printed transcript: fix Whisper errors with `word_fixes` (one word -> one or several words; "" deletes), remove noise tokens like "(suara" with `drop_words`. With a script, spelling comes from the script. Check numbers and names against the script or the source (e.g. "1914" was really 2014). Never delete a tail Whisper "hallucination" before checking audio energy (per-0.25 s RMS): his "Bye bye, my name is AJ" at the end was real.

Grade: his phone footage often has a teal cast and is dim. Indoor start: `colorchannelmixer=rr=1.21:gg=0.96:bb=0.97,eq=gamma=1.22:contrast=1.05:saturation=1.06,unsharp=5:5:0.4` (rr 1.25 turned a white wall pink). Bright car takes need only `eq=contrast=1.06:saturation=1.1,colorbalance=rm=0.04:bm=-0.03,unsharp=5:5:0.3`. Sample a frame before and after. Instagram safe zones: keep text out of the top ~14% and bottom ~20% where possible.

Unscripted takes (e.g. recorded while driving): Whisper small mangles a lot. For the lines you keep, split at short silences (`silencedetect` -30 dB, d 0.13) and re-transcribe those short chunks with `sherpa-onnx-whisper-turbo` (GitHub release `asr-models/sherpa-onnx-whisper-turbo.tar.bz2`); turbo drops words on long chunks, so keep chunks under ~6 s. With `--whisper-language=id` Whisper silently translates his English sentences into Indonesian: re-run English-sounding chunks with `en`. When you cut by hand (your own segment list), build `transcript.json` from your clean text spread over each piece with `reels_edit.spread`, and use `reels_edit.cut_segments` for `trimmed.mp4`.

## Shot planning (the core of this style)

Go through the transcript sentence by sentence and give each beat a visual. Rules:

- One shot every 2.5-4 s on average. The printed "avg Xs per shot" after render should be 4 or less. Zoom alternation alone does not count.
- Name a thing -> show it. Number -> pop or card. Contrast/"tapi"/"ternyata" -> pattern break (pop, flash, card). Old belief -> sticker with a red X when he says it is wrong. A person -> their picture (real photos only from AJ's Drive; never AI faces of real named people).
- **AJ rule (Nov 2026): every cut-out of him sits bottom-right, never bottom-centre.** In every `full` shot set `x` 0.70 (the engine default is now 0.70); keep stickers and pops clear of that corner.
- Mix layouts, never the same one twice in a row: roughly 35% talk (some with a pop or sticker), 25% `full` (him small over the scene), 20% `top` (picture band, his head over it), 10% `cutaway`, 1-2 `card`, 1 `bg` swap.
- Hook (first 3-6 s): header on from frame 0 until the hook question is said; first visual change by ~1.5-3.5 s.
- About 6 to 8 transitions per minute: `flash` on emotional turns, `whip` on "terus/lalu/then", `zoom` into a fact. The rest are hard cuts.
- Last 5 s: CTA as a comment question or "link di bio", then the logo outro.
- Real story about AJ (his 18 kg, family, clients): use his own photos from Drive B-roll > Personal (`1xVjHS0y6ci509JnhWLKLRoDete-4gQQX`, files named randomly: look at each) before any AI image. He wants real faces and real before/after. Blur names in chat screenshots.

### Layouts (`shots[].layout`)

| layout | what it looks like | key fields |
|---|---|---|
| `talk` | his normal frame (graded, eased zoom). `bg` = replace his room with an image | `bg`, `bg_blur` |
| `top` | picture band across the top, his head drawn over it | `image` or `images` (side by side, `stack` for vertical), `top_h` 0.40-0.46, `fit: "cards"` = tilted white-border photo cards instead of a band, `bottom` = second band at the bottom |
| `full` | scene full screen, him cut out and scaled, standing at the bottom | `image`, `scale` 0.6-0.72 (1.0 = background swap at full size), `x` 0.70 = bottom-right (default, AJ's rule; do not centre him), `bg_dim` |
| `cutaway` | picture or clip only, voice continues | `image` (stills or .mp4) |
| `card` | plain colour card with kinetic lines appearing as he says them, no captions | `color` (paper, navy, ink or hex), `lines`: `{text, on, size, font: sans/serif, weight, color}` |

Every shot: `from` (phrase that starts it) or `t`, optional `until`/`t_end` (then plain talk resumes), `tr` (`cut`, `flash`, `whip`, `zoom`, `fade`), `kb` Ken Burns (`in`, `out`, `left`, `right`, `none`; cycles by default), `kb_amt`, `focus` [x, y] crop focus 0-1, `cap_y`, `captions: false`, `zoom` extra. Shots must be listed in time order; phrases are searched after the previous shot.

### Overlays

- `header`: `label` (yellow chip), `line1` (white), `line2` (yellow), `sub`, `until` (phrase) or `dur`, `y` (0.125 default), `scale`, colours `color1`, `color2`, `label_bg`. Keep his face clear: sits at y 0.12-0.27; if his face is that high, lower `scale` or start with a `full` shot.
- `pops`: big words. `text`, `on`, `style` (`display` = AJ's default: Playfair upright, `italic: true` for Playfair italic, `kicker_caps: false` keeps the kicker's case, e.g. "program ageLOC® TRME®"; `scrim`/`scrim_alpha` for the band behind; `bold` heavy sans with outline, yellow (old look, avoid); `serif` Playfair italic; `place` tracked caps location title; `stroke` outline only), `kicker` (small line above), `y`, `size`, `color`, `behind: true` (drawn behind him, the "a culture" effect: works when the word sits where his head/shoulders cover only part of it, e.g. above his head in a `full` shot), `dur` or `hold`, `cross_shots`. Captions hide while a pop is on (`hide_caption: false` to keep them). A pop ends at the next shot change. The engine prints a NOTE when a behind-pop is more than 35% hidden: fix it.
- `stickers`: photo/screenshot cards that slide in. `image`, `on`, `until`/`dur`, `x`, `y` (keep them above his chin or beside him, not across the caption line; the caption hides if they overlap), `w`, `h` (crop to height), `rot`, `x_on` (phrase that draws the red X).
- `cta`: `{"on": "...", "text": "DM aku", "kicker": "Let's just talk", "style": "display", "italic": true, "color": "#FFB078", "y": 0.30}`; captions hide after it unless `hide_captions: false` (keep them on when his sign-off follows).
- Captions: `caption_y` 0.70 (chest, below his face), auto-placed above his head in `full` shots. `max_words` 4, `caption_scale`, `active_color` (default yellow #FFD84D), `translation_font` serif, `breaks` (phrases after which a caption must end, when Whisper dropped the full stop).
- `grade`, `zoom` 1.10, `zoom_every` 3.6, `zoom_center_y` (face height, sample a frame; ~0.45 for his usual framing).

### Translations

Line 2 is the translation into the other language: he speaks Indonesian -> English line; English -> Indonesian line. Mixed: translate into whichever language the line is not mostly in. Run `python3 /tmp/reels/story_edit.py chunks work cues.json`, then set `"translations"` to a list in the printed order (or a dict chunk -> text). Natural, short, same meaning, no added words; numbers as he says them; keep his English terms (body age, fat loss). Re-run `chunks` after changing `word_fixes`, `drop_words`, `breaks` or `max_words`, because the chunks change.

## B-roll cost ladder (cheapest first)

Goal: zero or near-zero spend per video. Count the beats that need a picture, then fill them in this order, and stop as soon as a beat is covered.

**0. Spend less pictures.** A beat can be a text `card`, a `pop`, or a `talk` shot with a sticker instead of a new image. One image can serve twice (a `top` band, later a `full` shot with different `focus`). About 8 to 12 images per minute is enough.

**1. AJ's Drive library (free, first).** Reels Assets > B-roll > Backgrounds `1cKaZXf5pS5i1CYUnPYSDxB1Fv2ZzlB0E` and Personal `1xVjHS0y6ci509JnhWLKLRoDete-4gQQX`. Search by file name first (`search_files` with `parentId`), then look. Real story beats (his 18 kg, family) always use Personal photos.

**2. Unsplash (free, via the Unsplash connector).** `mcp__Unsplash__search_photos` with a short English query per concept, `plus: "none"` (never Unsplash+, it is paid and watermarked), `orientation` portrait for `full`/`cutaway`/`bg`, landscape for `top`, squarish for stickers. Look at the thumbnails, pick, then `mcp__Unsplash__download_asset` with the photo `id` (this records the download as Unsplash requires) and `curl -sSL -o /tmp/reels/broll/<name>.jpg "<url>"` (add `&w=1920` to the URL to keep files small). Good for generic beats: office, kitchen, gym, bedroom, laptop at night, scale, lab, park, family. Weak for Indonesian-specific food and places (nasi padang, gorengan, tempe, galon): use step 4 for those.
- Needs, once: the Unsplash account email confirmed (the connector answers "email address has not been confirmed" until then) and `images.unsplash.com` + `unsplash.com` in claude.ai Settings > Capabilities > allowed domains. If either is missing, tell AJ in one line and skip to the next step for this video.

**3. invideo stock (stock photos and short video clips).** Only when `mcp__invideo_Editor__current_user` shows `credits_remaining` > 0: placing stock costs a small credit charge (or an iStock license), searching is free. Flow: `list_projects`/`new_project`, `register` a name, `search_library` (`stock_image` or `stock_video`) and check the watermarked preview, `add_media` to a timeline, `export` (free), `read` the export card for the file URL, curl it. Stock video clips work as `cutaway` (the engine plays .mp4). The export file host must be in allowed domains: try the curl once, and if it is blocked, give AJ the host name in one line. With 0 credits, skip this step (Nov 2026: his invideo account had 0 credits).

**4. Canva AI (last resort, max 2 images per video).** AJ's Canva AI quota is almost used up (Nov 2026), so spend it only on beats nothing above covers and a text card or pop cannot carry, usually Indonesian-specific scenes. Before generating, retry Unsplash with a different English query (e.g. "street food Jakarta", "warung") and an invideo stock search if credits allow.

1. Write one prompt per shot. Style: "Realistic photo, natural light, phone-camera look", Indonesian context where it fits (Jakarta office, warung, nasi padang, Indonesian family), no text, labels, numbers or logos in the image, no AI faces of real named people. Aspect: `PORTRAIT_9_16` for `full`, `cutaway`, `bg`; `LANDSCAPE_16_9` for `top` bands and side-by-side; `SQUARE_1_1` for stickers.
2. Call `mcp__Canva__generate-image` for all of them in one turn (no widget here, so poll `get-generate-image-job` for each). Results give a MEDIA id plus only a 112 px preview.
3. Full size: `mcp__Canva__create-design` with `references` = up to 6 media ids, brief "exactly N pages, each page contains only one of the referenced photos in the order given, full-bleed, no text or other elements". Portrait images: format "Instagram Story"; landscape: "Presentation (16:9)". Poll `get-create-design-async-job` (~40 s). Canva does not always keep the order and sometimes repeats one image and drops another (seen Nov 2026): match each exported page to its preview by looking, and redo a missing one as a single-image design. `media.canva.com` + `export-download.canva.com` must be in allowed domains (already done).
4. `mcp__Canva__export-design` as jpg (quality 92, width 1080 height 1920 for Story; width 1920 for Presentation). It returns one signed URL per page in page order: `curl -sS -o /tmp/reels/broll/<name>.jpg "<url>"`.
5. Tile them and LOOK: garbled AI text (chalkboards, signs, papers), extra fingers, odd faces. Regenerate, crop with `focus`, use behind him at `full` scale, or dim. Check the page order matches.

If Canva fails, says the quota is used up, or an image cannot be made: say so plainly in one line, use a text card or pop for that beat, and carry on. Never use random web images (only Drive, Unsplash, invideo stock or Canva).

**After every video: grow the free library.** Upload each new image (Unsplash, invideo, Canva) to Drive B-roll > Backgrounds with `create_file` (base64 file reference, `disableConversionToGoogleType`), named by what it shows, e.g. `night-snacks-gorengan-martabak_portrait.jpg`, `scientist-lab-monitor_landscape.jpg`. Then step 1 covers more beats next time.

In the delivery line, say where the B-roll came from and what it cost (e.g. "9 dari Drive/Unsplash, 2 Canva AI").

## cues.json example (tested)

```json
{
  "grade": "eq=gamma=1.04:contrast=1.04:saturation=1.05,unsharp=5:5:0.3",
  "active_color": "#FFB078", "caption_weight": 500, "band_fade": 0.40,
  "zoom": 1.10, "zoom_center_y": 0.45, "caption_y": 0.70, "max_words": 4,
  "drop_words": ["(suara", "perbincangan)"],
  "word_fixes": {"klock": "kilo", "manasih": "mana sih", "EJ": "AJ", "1914": "2014"},
  "breaks": ["keluar lewat nafas"],
  "header": {"label": "Fat loss 101", "line1": "Turun 10 kilo,", "line2": "lemaknya ke mana?", "until": "ke mana sih"},
  "shots": [
    {"from": "Kalau kamu turun", "layout": "top", "image": "/tmp/reels/broll/scale.jpg", "top_h": 0.40, "tr": "zoom"},
    {"from": "Kirain dibakar", "layout": "full", "image": "/tmp/reels/broll/fire.jpg", "scale": 0.66, "tr": "flash"},
    {"from": "aku juga dulu", "layout": "talk"},
    {"from": "sebagian besar", "layout": "full", "image": "/tmp/reels/broll/breath.jpg", "scale": 0.62, "tr": "whip"},
    {"from": "Tahun 2014", "layout": "top", "image": "/tmp/reels/broll/journal.jpg", "top_h": 0.42, "tr": "whip"},
    {"from": "Dia fisikawan", "layout": "full", "image": "/tmp/reels/broll/physicist.jpg", "scale": 0.62, "x": 0.68},
    {"from": "Mereka itu", "layout": "cutaway", "image": "/tmp/reels/broll/fatcells.jpg", "tr": "zoom"},
    {"from": "Hasilnya", "layout": "card", "color": "paper", "tr": "flash", "lines": [
      {"text": "10 kg lemak", "size": 44, "weight": 600},
      {"text": "8,4 kg", "on": "8.4", "size": 120, "weight": 800, "color": "#c2410c"},
      {"text": "keluar lewat napas", "on": "lewat nafas", "size": 52, "font": "serif"}]},
    {"from": "Sisanya", "layout": "talk", "tr": "zoom"}
  ],
  "pops": [
    {"text": "18 kilo", "on": "18 kilo", "style": "display", "color": "#FFB078", "y": 0.60, "size": 140},
    {"text": "lewat napas", "on": "lewat nafas", "style": "display", "italic": true, "behind": true, "y": 0.37, "size": 120},
    {"text": "sains", "kicker": "pakai", "on": "sains", "style": "display", "italic": true, "y": 0.62},
    {"text": "1,6 kg", "kicker": "sisanya jadi air", "on": "1.6", "style": "display", "color": "#FFB078", "y": 0.58, "size": 130}
  ],
  "stickers": [{"image": "/tmp/reels/broll/fire.jpg", "on": "aku juga dulu", "until": "pernah turun",
                "w": 0.42, "h": 0.26, "y": 0.30, "rot": -4, "x_on": "padahal"}],
  "cta": {"on": "komen di bawah", "text": "KOMEN DI BAWAH", "kicker": "Kamu tim mana?"},
  "translations": ["Where does your fat", "go?", "..."]
}
```

Pops, stickers and shots are each matched in list order: keep every list in time order.

## Render and verify

```bash
python3 /tmp/reels/story_edit.py render work cues.json out.mp4 --frames 0.1,4.0,9.5,20.0   # stills only, seconds
python3 /tmp/reels/story_edit.py render work cues.json out.mp4                              # full, ~2x real time
/tmp/reels/mix.sh out.mp4 /tmp/reels/music/<track>.mp3 /tmp/reels/logo/outro-card.png final.mp4
```

Preview frames first (frame 0, hook, each layout type, each pop/sticker, card, CTA), tiled into one sheet. Check: frame 0 shows the header; header and captions never cover his eyes/mouth; text not clipped; cut-out edges clean (hair, hands); B-roll has no garbled text; every NOTE resolved; "avg per shot" 4 s or less. After the mix, sample frames across `final.mp4` including the outro, and loudness (~-16 LUFS). Claude cannot hear audio: say so if asked about the music.

## Music and logo outro (same as his approved reels)

Drive Reels Assets > Musik (`1GFSs_KQsZUqKCrMhpEz2DGqXIe0vQMIM`): quiet-pages `1lD44hhgk5SM1Pw7TQqtyVmqxk09CxxiQ`, quiet-pages 2 `1YC1dFC7oJDtEm95OUJGyF1_lApdXkled`, quiet-turning `1c0dPKNru2sjXuk_QSLhBwk7dAeDs7f3d`, wanderer `1KJ9u2Q78lUAEBHROy1BbXRoDPMLUVios`. `download_file_content` saves the mp3 to a tool-results file: copy it to /tmp/reels/music/. Logo white transparent "Untitled design - 2.png" `1Nlb04n6lcMcvreQjs3E4DoIC57rmzRbG` -> /tmp/reels/logo/aj_white.png. Build the outro card once:

```bash
cd /tmp/reels && python3 - <<'PY'
import sys; sys.path.insert(0, '/tmp/reels')
from PIL import Image, ImageDraw
from reels_edit import vfont, tracked_w, tracked_draw
F = '/tmp/reels/fonts/'
c = Image.new('RGB', (1080, 1920), (2, 15, 37))
lg = Image.open('logo/aj_white.png').convert('RGBA').resize((1000, 1000), Image.LANCZOS)
c.paste(lg, (40, 330), lg)
d = ImageDraw.Draw(c)
f1 = vfont(F + 'Jost.ttf', 46, 500); s = '@ajjonathanong'; w = tracked_w(d, s, f1, 10)
tracked_draw(d, (1080 - w) / 2, 1300, s, f1, (255, 255, 255), 10)
d.rectangle((510, 1338, 570, 1340), fill=(255, 255, 255))
f2 = vfont(F + 'PlayfairItalic.ttf', 70, 500); s2 = 'your fat loss coach'; w2 = d.textlength(s2, font=f2)
d.text(((1080 - w2) / 2, 1440), s2, font=f2, fill=(255, 176, 120), anchor='ls')
c.save('logo/outro-card.png')
PY
```

`/tmp/reels/mix.sh`:

```bash
#!/bin/bash
# usage: mix.sh in.mp4 music.mp3 outro-card.png final.mp4
set -e
IN=$1; MUS=$2; CARD=$3; OUTF=$4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN"); OUT=${OUT:-6.5}; XF=0.7; FD=${FD:-4.5}   # AJ: end card ~6 s, slow music fade
TOT=$(python3 -c "print($D+$OUT-$XF)"); OFF=$(python3 -c "print($D-$XF)"); FO=$(python3 -c "print($TOT-$FD)")
ffmpeg -v error -y -i "$IN" -loop 1 -framerate 30 -t $OUT -i "$CARD" -i "$MUS" -filter_complex "
[1:v]scale=1080:1920,format=yuv420p,fade=t=in:st=0.5:d=0.9,setsar=1,fps=30,settb=AVTB[o];
[0:v]setsar=1,fps=30,settb=AVTB[v0];
[v0][o]xfade=transition=fade:duration=$XF:offset=$OFF[v];
[2:a]atrim=0:$TOT,asetpts=PTS-STARTPTS,loudnorm=I=-21:TP=-3:LRA=11,afade=t=in:d=0.8,afade=t=out:st=$FO:d=$FD[m];
[0:a]apad=whole_dur=$TOT,asplit=2[vo][sc];
[m][sc]sidechaincompress=threshold=0.04:ratio=3:attack=20:release=600[md];
[vo][md]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.85,loudnorm=I=-16:TP=-1.5:LRA=11[a]" -map "[v]" -map "[a]" -t $TOT -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUTF"
echo "mixed $OUTF ($TOT s)"
```

Music bed -21 LUFS with light ducking is the level AJ approved. After his last word the ducking releases, so the music swells back under the end card and fades over `FD` seconds. No sound effects (he rejected whoosh/pop SFX). Prefer a positive, hopeful track ("A New Beginning" `1EkoQfAGhUT3-xuW8PcqJd8Buiz_Mce03`).

## Deliver

SendUserFile the final mp4, one or two lines: length, how many B-roll images, transcript fixes worth knowing, which music. Same file works for IG Reels and YouTube Shorts (under 3 min, 9:16). Offer the Instagram caption in one line. If something failed (Canva, matte, a missing photo), say what and what you used instead. Save new photos he sends (his game, clients' before/after) to Drive B-roll > Personal with descriptive names.

## Cover (when asked)

Editorial, matching the reel: **his real frame, no cut-out** (cut-outs from the car footage look rough on a still). Scan frames every 1 s as a contact sheet of face crops and pick one with eye contact and a smile (the sign-off "bye bye" moment worked; mid-word frames with half-closed eyes looked "jelek banget"). Layout 1080x1920 with everything inside the 4:5 band (y 285-1635): dark gradient from the top for the header (tracked-caps orange label with rules, Playfair 600 white line, big Playfair italic orange line), darker left side for 1-2 tilted white-border proof cards (e.g. his game cover, his before/after) with tracked-caps labels under them, his face clear on the right. Export `cover_9x16.jpg` and the grid crop `cover_4x5.jpg` (y 285-1635).

## Publishing (Metricool, only after he says to post)

- Metricool brand `8372319` (timezone Asia/Jakarta). Connected: Instagram, TikTok, YouTube, Threads; re-check with `getBrandSettings` before saying a network is missing.
- **Time:** check `getBestTimeToPostByNetwork` first and say why. His audience peaks around **10:00 WIB** (18:00 second); Wednesday 10:00 is the week's best, late night is ~10x weaker. Never default to "as soon as possible" late at night.
- **Video hosting:** Drive uploads of big videos fail from here and GitHub releases are blocked, so push the final mp4 and cover to an orphan branch `reel-media` of `ajthereal/alvacy` (website untouched) and use `https://raw.githubusercontent.com/ajthereal/alvacy/reel-media/<file>`. Metricool copies the media to its own storage; afterwards the files can be removed from the branch.
- One post per network with its own text: Instagram `REEL` with `videoThumbnailUrl` = cover; TikTok needs `tiktokData.title` (cover only applies on Business accounts); YouTube `type: short`, `title`, `madeForKids: false`, **no** custom thumbnail (rejected unless the channel is verified); Threads with the video and the Threads text (max 500 characters).
- Captions per platform, all through aj-voice-check: IG (chat voice, short blocks, CTA DM/link in bio body age, share line, 2-3 hashtags incl. #transformwithST), Threads (story-first, no hashtags needed, CTA "cek body age gratis di link bio"), TikTok (one short paragraph + 4-5 searchable hashtags). No rhetorical question right before the CTA.
- After scheduling, update the Notion Pipeline row (Status Scheduled, Publish Date) if he wants it.

## Copy rules (all on-screen text, captions, Instagram caption)

- Public copy: AJ is "Distributor Nu Skin Resmi". Product name exactly ageLOC® TRME®, only as a small secondary line; main branding #transformwithST.
- No MLM jargon, no income claims, no medical cure claims ("dikenal membantu", not "menyembuhkan"). Keep English terms Indonesians use (body age, fat loss, lean mass).
- aku/kamu, Jakarta-style ID-EN mix. Run the aj-voice-check skill on the header, pops, card lines, CTA and Instagram caption. No colon setups.
- Instagram caption: chat voice, 3-5 short uneven lines, his slang, CTA to the link in bio (free body age assessment) and a comment question, 2-3 hashtags incl. #transformwithST.

## Engine: /tmp/reels/story_edit.py (tested)

```python
#!/usr/bin/env python3
"""
story_edit.py - "Story" reels for AJ: his cut-out over B-roll, a new picture every 2-4 s,
hook header, bilingual captions with an active-word highlight, big pop words (also behind him),
stickers with a red X, kinetic text cards, flash/whip transitions.

Needs reels_edit.py (stage 1 transcribe + helpers) in the same folder, fonts in FONT_DIR,
rvm.onnx next to this file (or RVM_MODEL), numpy, cv2, Pillow, onnxruntime.

  python3 story_edit.py matte  WORKDIR                  # person matte for trimmed.mp4 -> WORKDIR/alpha.mkv
  python3 story_edit.py chunks WORKDIR CUES.json        # caption chunks to translate -> WORKDIR/chunks.json
  python3 story_edit.py render WORKDIR CUES.json OUT.mp4 [--from S --to S] [--frames 3.0,12.5]
"""
import sys, os, re, json, subprocess, argparse, math, shutil
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reels_edit  # noqa: E402,F401  (stage 1 lives there)
from reels_edit import probe, norm, vfont, tracked_w, tracked_draw, shadowed, blend, make_chunks, display  # noqa

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))
YELLOW = (255, 216, 77)
ORANGE = (255, 176, 120)
INK = (20, 17, 15)
PAPER = (244, 239, 230)
RED = (226, 36, 36)


def col(c, default=(255, 255, 255)):
    if c is None:
        return default
    if isinstance(c, (list, tuple)):
        return tuple(c[:3])
    named = {"yellow": YELLOW, "accent": YELLOW, "orange": ORANGE, "white": (255, 255, 255), "ink": INK,
             "red": RED, "paper": PAPER, "navy": (23, 37, 84), "maroon": (150, 20, 50)}
    if c in named:
        return named[c]
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def ease(p):
    p = min(1.0, max(0.0, p))
    return p * p * p * (p * (p * 6 - 15) + 10)


def out_back(p):
    p = min(1.0, max(0.0, p))
    c1 = 1.70158
    return 1 + (c1 + 1) * (p - 1) ** 3 + c1 * (p - 1) ** 2


# ------------------------------------------------------------------ words
def load_words(workdir, cues):
    tr = json.load(open(os.path.join(workdir, "transcript.json")))
    words = [list(w) for w in tr["words"] if re.search(r"\w", w[0])]
    drop = {norm(x) for x in cues.get("drop_words", [])}
    words = [w for w in words if norm(w[0]) not in drop]
    fixes = {norm(k): v for k, v in cues.get("word_fixes", {}).items()}
    out = []
    for w in words:
        n = norm(w[0])
        if n in fixes:
            rep = fixes[n]
            punct = w[0][-1] if re.search(r"[,.!?]$", w[0]) else ""
            parts = rep.split()
            if len(parts) > 1:      # one wrong word -> several right words, spread in time
                step = (w[2] - w[1]) / len(parts)
                for i, p in enumerate(parts):
                    out.append([p + (punct if i == len(parts) - 1 else ""), w[1] + i * step, w[1] + (i + 1) * step])
                continue
            if rep == "":
                continue
            w[0] = rep + punct
        out.append(w)
    return out, tr


def find(words, phrase, after=0.0):
    toks = [norm(x) for x in str(phrase).split() if norm(x)]
    if not toks:
        return None
    nw = [norm(w[0]) for w in words]
    for i in range(len(nw) - len(toks) + 1):
        if words[i][1] + 1e-6 >= after and nw[i:i + len(toks)] == toks:
            return i
    return None


def when(words, spec, after=0.0, key_t="t", key_on="on", end=False):
    """resolve a time from spec[key_t] or the phrase spec[key_on]; end=True -> end of the phrase"""
    if spec.get(key_t) is not None:
        return float(spec[key_t])
    ph = spec.get(key_on)
    if not ph:
        return None
    i = find(words, ph, after - 0.01)
    if i is None:
        return None
    if end:
        n = len([x for x in str(ph).split() if norm(x)])
        return words[i + n - 1][2]
    return words[i][1]


def caption_chunks(words, cues):
    # Whisper often drops full stops: 'breaks' lists phrases after which a caption must end
    ws = [list(w) for w in words]
    nw = [norm(w[0]) for w in ws]
    for ph in cues.get("breaks", []):
        toks = [norm(x) for x in ph.split() if norm(x)]
        for i in range(len(nw) - len(toks) + 1):
            if toks and nw[i:i + len(toks)] == toks:
                j = i + len(toks) - 1
                if not re.search(r"[,.!?;:]$", ws[j][0]):
                    ws[j][0] += ","
    return make_chunks(ws, cues.get("max_words", 4), cues.get("max_chars", 26))


def chunk_text(c):
    return " ".join(display(w[0]) for w in c)


# ------------------------------------------------------------------ matte
def stage_matte(a):
    import onnxruntime as ort
    trimmed = os.path.join(a.workdir, "trimmed.mp4")
    W, H, fps, dur = probe(trimmed)
    mw, mh = W, H   # full resolution: clean hair/face edges (about 0.3 s per frame)
    mp = os.environ.get("RVM_MODEL", os.path.join(HERE, "rvm.onnx"))
    so = ort.SessionOptions()
    so.intra_op_num_threads = os.cpu_count() or 2
    sess = ort.InferenceSession(mp, so, providers=["CPUExecutionProvider"])
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", trimmed, "-vf", f"scale={mw}:{mh}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    out = os.path.join(a.workdir, "alpha.mkv")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{mw}x{mh}",
                            "-r", f"{fps:.3f}", "-i", "-", "-c:v", "ffv1", out], stdin=subprocess.PIPE)
    rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
    dsr = np.array([a.downsample], np.float32)
    n, fsz = 0, mw * mh * 3
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        x = (np.frombuffer(buf, np.uint8).reshape(mh, mw, 3).astype(np.float32) / 255.0).transpose(2, 0, 1)[None]
        _, pha, *rec = sess.run(None, {"src": x, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3],
                                       "downsample_ratio": dsr})
        enc.stdin.write((pha[0, 0] * 255).clip(0, 255).astype(np.uint8).tobytes())
        n += 1
        if n % 300 == 0:
            print(f"matte {n / fps:.0f}s / {dur:.0f}s", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print(f"Matte written: {out} ({n} frames, {mw}x{mh})")


# ------------------------------------------------------------------ chunks for translation
def stage_chunks(a):
    cues = json.load(open(a.cues))
    words, _ = load_words(a.workdir, cues)
    ch = caption_chunks(words, cues)
    lst = [chunk_text(c) for c in ch]
    json.dump(lst, open(os.path.join(a.workdir, "chunks.json"), "w"), ensure_ascii=False, indent=1)
    for i, c in enumerate(ch):
        print(f"{i:3d} {c[0][1]:6.2f}  {chunk_text(c)}")
    print(f"\n{len(lst)} chunks -> {a.workdir}/chunks.json. Put translations in cues 'translations' "
          f"as a dict {{chunk text: translation}} (or a list in the same order).")


# ------------------------------------------------------------------ media (B-roll stills and clips)
VID_EXT = (".mp4", ".mov", ".m4v", ".webm", ".mkv")


def cover(img, w, h, focus=(0.5, 0.5)):
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    nw, nh = max(w, int(round(iw * s))), max(h, int(round(ih * s)))
    r = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    x0 = int((nw - w) * focus[0])
    y0 = int((nh - h) * focus[1])
    return r[y0:y0 + h, x0:x0 + w]


class Media:
    cache = {}

    def __init__(self, path, focus=(0.5, 0.5)):
        self.path, self.focus = path, tuple(focus)
        self.video = path.lower().endswith(VID_EXT)
        self.cap, self.cap_t, self.last = None, None, None
        if not self.video:
            im = Image.open(path).convert("RGB")
            self.img = np.asarray(im)

    def base(self, w, h):
        key = (self.path, w, h, self.focus)
        if key not in Media.cache:
            Media.cache[key] = cover(self.img, w, h, self.focus)
        return Media.cache[key]

    def frame(self, lt, w, h, kb="in", dur=3.0, kb_amt=0.08):
        if self.video:
            if self.cap is None or self.cap_t is None or lt < self.cap_t - 0.05 or lt > self.cap_t + 1.0:
                if self.cap is None:
                    self.cap = cv2.VideoCapture(self.path)
                    self.vfps = self.cap.get(cv2.CAP_PROP_FPS) or 30
                    self.vdur = (self.cap.get(cv2.CAP_PROP_FRAME_COUNT) or 1) / self.vfps
                self.cap.set(cv2.CAP_PROP_POS_MSEC, (lt % max(0.5, self.vdur)) * 1000)
                self.cap_t = lt
                self.last = None
            while self.last is None or self.cap_t <= lt:
                ok, f = self.cap.read()
                if not ok:
                    self.cap.set(cv2.CAP_PROP_POS_MSEC, 0)
                    ok, f = self.cap.read()
                    if not ok:
                        break
                self.last = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
                self.cap_t += 1.0 / self.vfps
            base = cover(self.last, w, h, self.focus)
        else:
            base = self.base(w, h)
        if kb in (None, "none") or kb_amt <= 0:
            return base
        p = ease(lt / max(0.5, dur)) if kb != "punch" else 1 - ease(lt / 0.35)
        if kb == "in":
            z, dx = 1.0 + kb_amt * p, 0
        elif kb == "out":
            z, dx = 1.0 + kb_amt * (1 - p), 0
        elif kb == "left":
            z, dx = 1.0 + kb_amt, (0.5 - p) * kb_amt * w * 0.9
        elif kb == "right":
            z, dx = 1.0 + kb_amt, (p - 0.5) * kb_amt * w * 0.9
        elif kb == "punch":
            z, dx = 1.0 + 0.18 * p, 0
        else:
            z, dx = 1.0, 0
        M = np.float32([[z, 0, (1 - z) * w / 2 + dx], [0, z, (1 - z) * h / 2]])
        return cv2.warpAffine(base, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ text graphics
class Gfx:
    def __init__(self, W, H, cues):
        self.W, self.H, self.k, self.cues = W, H, W / 720.0, cues
        self.sans = os.path.join(FONT_DIR, "Jost.ttf")
        self.serif_i = os.path.join(FONT_DIR, "PlayfairItalic.ttf")
        self.d = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
        self.cache = {}

    def f(self, which, size, wght):
        key = (which, int(size), wght)
        if key not in self.cache:
            path = {"sans": self.sans, "serif": self.serif_i}.get(which, which)
            self.cache[key] = vfont(path, size, wght)
        return self.cache[key]

    # ---- bilingual caption: line 1 = what he says (active word highlighted), line 2 = translation
    def caption(self, words, active, tr_line):
        key = ("cap", tuple(w[0] for w in words), active, tr_line)
        if key in self.cache:
            return self.cache[key]
        k, c = self.k, self.cues
        cs = c.get("caption_scale", 1.0)
        f1 = self.f("sans", 34 * k * cs, c.get("caption_weight", 600))
        f2 = self.f("serif" if c.get("translation_font", "serif") == "serif" else "sans",
                    27 * k * cs, 500)
        act = col(c.get("active_color"), YELLOW)
        c2 = col(c.get("translation_color"), (255, 255, 255))
        toks = [display(w[0]) for w in words]
        gap = self.d.textlength(" ", font=f1)
        ws = [self.d.textlength(t, font=f1) for t in toks]
        w1 = sum(ws) + gap * (len(toks) - 1)
        w2 = self.d.textlength(tr_line, font=f2) if tr_line else 0
        pad = int(30 * k)
        Wd = int(max(w1, w2) + 2 * pad)
        l1h, l2h = 34 * k * cs, 30 * k * cs
        Hd = int(pad * 2 + l1h + (l2h + 10 * k if tr_line else 0) + 10 * k)

        def paint(dr, dx, dy, cf):
            x = (Wd - w1) / 2
            y = pad + l1h
            for i, t in enumerate(toks):
                fill = (act if i == active else (255, 255, 255)) + (255,)
                dr.text((x + dx, y + dy), t, font=f1, fill=cf(fill), anchor="ls")
                x += ws[i] + gap
            if tr_line:
                dr.text(((Wd - w2) / 2 + dx, y + l2h + 6 * k + dy), tr_line, font=f2,
                        fill=cf(c2 + (235,)), anchor="ls")
        im = shadowed((Wd, Hd), paint, 6 * k, 2 * k, 200)
        self.cache[key] = im
        return im

    # ---- hook header: small label chip + 1-2 bold lines + optional small sub line
    def header(self, h):
        """editorial: tracked-caps label, serif line 1, serif italic accent line 2"""
        key = ("hdr", json.dumps(h, sort_keys=True))
        if key in self.cache:
            return self.cache[key]
        k, W = self.k, self.W
        sc = h.get("scale", 1.0)
        label, l1, l2 = h.get("label", "").upper(), h.get("line1", ""), h.get("line2", "")
        acc = col(h.get("color2"), ORANGE)
        fl = self.f("sans", 19 * k * sc, 500)
        tr = 6 * k * sc
        size = 54 * k * sc
        while True:
            f1 = self.f(os.path.join(FONT_DIR, "Playfair.ttf"), size, 600)
            f2 = self.f("serif", size * 1.18, 500)
            if max(self.d.textlength(l1, font=f1), self.d.textlength(l2, font=f2)) <= W * 0.88 or size < 28 * k:
                break
            size -= 2 * k
        lw = tracked_w(self.d, label, fl, tr) if label else 0
        y_l = 26 * k
        y1 = y_l + (30 * k if label else 0) + size * 0.95
        y2 = y1 + size * 1.22
        Hd = int(y2 + size * 0.5)

        def paint(dr, dx, dy, cf):
            if label:
                x0 = (W - lw) / 2
                ln = 26 * k
                dr.rectangle((x0 - ln - 14 * k + dx, y_l - 7 * k + dy, x0 - 14 * k + dx, y_l - 5.5 * k + dy), fill=cf(acc + (220,)))
                dr.rectangle((x0 + lw + 14 * k + dx, y_l - 7 * k + dy, x0 + lw + 14 * k + ln + dx, y_l - 5.5 * k + dy), fill=cf(acc + (220,)))
                tracked_draw(dr, x0 + dx, y_l + dy, label, fl, cf(acc + (255,)), tr)
            w1 = self.d.textlength(l1, font=f1)
            dr.text(((W - w1) / 2 + dx, y1 + dy), l1, font=f1, fill=cf((255, 255, 255, 255)), anchor="ls")
            w2 = self.d.textlength(l2, font=f2)
            dr.text(((W - w2) / 2 + dx, y2 + dy), l2, font=f2, fill=cf(acc + (255,)), anchor="ls")
        im = shadowed((W, Hd), paint, 12 * k, 3 * k, 210)
        self.cache[key] = im
        return im

    # ---- big pop word (also usable behind him). style: bold | serif | place | stroke
    def pop(self, p):
        key = ("pop", json.dumps(p, sort_keys=True))
        if key in self.cache:
            return self.cache[key]
        k, W = self.k, self.W
        st = p.get("style", "bold")
        if st == "display":
            return self.pop_display(p, key)
        text, kicker = p["text"], p.get("kicker", "")
        cc = col(p.get("color"), YELLOW if st in ("bold", "stroke") else (255, 255, 255))
        lines = p.get("lines") or ([text] if len(text) <= 12 or " " not in text else
                                   [" ".join(text.split()[:max(1, len(text.split()) // 2)]),
                                    " ".join(text.split()[max(1, len(text.split()) // 2):])])
        if st == "place":
            text = text.upper()
            lines = [text]
        size = (p.get("size", 130 if st != "place" else 92)) * k
        tr = size * 0.32 if st == "place" else 0
        while True:
            fnt = self.f("serif", size, 500) if st == "serif" else self.f("sans", size, 400 if st == "place" else 800)
            mw = max((tracked_w(self.d, l, fnt, tr) if tr else self.d.textlength(l, font=fnt)) for l in lines)
            if mw <= W * 0.9 or size < 40 * k:
                break
            size -= 4 * k
            tr = size * 0.32 if st == "place" else 0
        fk = self.f("sans", size * (0.3 if st != "place" else 0.28), 500 if st == "place" else 600)
        lh = size * 0.92
        top = size * 0.45 if kicker else size * 0.15
        Hd = int(top + lh * len(lines) + size * 0.35)
        stroke = int(size * 0.05) if st in ("bold", "stroke") else 0

        def paint(dr, dx, dy, cf):
            y = top + size * 0.8
            if kicker:
                kw = self.d.textlength(kicker, font=fk)
                dr.text(((W - kw) / 2 + dx, top - size * 0.08 + dy), kicker, font=fk,
                        fill=cf((255, 255, 255, 245)), anchor="ls")
            for l in lines:
                if tr:
                    lw = tracked_w(dr, l, fnt, tr)
                    tracked_draw(dr, (W - lw) / 2 + dx, y + dy, l, fnt, cf(cc + (255,)), tr)
                else:
                    lw = self.d.textlength(l, font=fnt)
                    if st == "stroke":
                        dr.text(((W - lw) / 2 + dx, y + dy), l, font=fnt, fill=cf((0, 0, 0, 0)), anchor="ls",
                                stroke_width=max(3, int(size * 0.03)), stroke_fill=cf(cc + (255,)))
                    else:
                        dr.text(((W - lw) / 2 + dx, y + dy), l, font=fnt, fill=cf(cc + (255,)), anchor="ls",
                                stroke_width=stroke, stroke_fill=cf((15, 12, 10, 200)) if stroke else None)
                y += lh
        im = shadowed((W, Hd), paint, 12 * k, 4 * k, 150 if p.get("behind") else 190)
        self.cache[key] = im
        return im

    def pop_display(self, p, key):
        """editorial pop: serif word (upright or italic), small tracked-caps kicker, soft shadow"""
        k, W = self.k, self.W
        text, kicker = p["text"], (p.get("kicker", "").upper() if p.get("kicker_caps", True) else p.get("kicker", ""))
        acc = col(p.get("color"), (255, 255, 255))
        kc = col(p.get("kicker_color"), ORANGE)
        ital = p.get("italic", False)
        size = p.get("size", 120) * k
        while True:
            fnt = self.f("serif", size, 500) if ital else self.f(os.path.join(FONT_DIR, "Playfair.ttf"), size, 600)
            if self.d.textlength(text, font=fnt) <= W * 0.88 or size < 36 * k:
                break
            size -= 3 * k
        fk = self.f("sans", max(21 * k, size * 0.19), 500)
        tr = 5 * k
        kw = tracked_w(self.d, kicker, fk, tr) if kicker else 0
        top = size * 0.42 if kicker else size * 0.12
        Hd = int(top + size * 1.25)
        tw = self.d.textlength(text, font=fnt)

        def paint(dr, dx, dy, cf):
            if kicker:
                tracked_draw(dr, (W - kw) / 2 + dx, top - size * 0.02 + dy, kicker, fk, cf(kc + (255,)), tr)
            dr.text(((W - tw) / 2 + dx, top + size * 0.95 + dy), text, font=fnt, fill=cf(acc + (255,)), anchor="ls")
        im = shadowed((W, Hd), paint, 14 * k, 3 * k, 230)
        self.cache[key] = im
        return im

    # ---- photo / screenshot sticker card with white border and shadow
    def sticker(self, s):
        key = ("stk", json.dumps(s, sort_keys=True))
        if key in self.cache:
            return self.cache[key]
        k, W = self.k, self.W
        im = Image.open(s["image"]).convert("RGBA")
        tw = int(W * s.get("w", 0.62))
        th = int(im.size[1] * tw / im.size[0])
        if s.get("h"):
            th = int(self.H * s["h"])
            im = Image.fromarray(cover(np.asarray(im.convert("RGB")), tw, th)).convert("RGBA")
        else:
            im = im.resize((tw, th), Image.LANCZOS)
        b = int(s.get("border", 8) * k) if s.get("border", 8) else 0
        r = int(s.get("radius", 10) * k)
        card = Image.new("RGBA", (tw + 2 * b, th + 2 * b), (0, 0, 0, 0))
        dr = ImageDraw.Draw(card)
        dr.rounded_rectangle((0, 0, tw + 2 * b - 1, th + 2 * b - 1), radius=r + b, fill=(255, 255, 255, 255))
        mask = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw - 1, th - 1), radius=r, fill=255)
        card.paste(im, (b, b), mask)
        pad = int(40 * k)
        canvas = Image.new("RGBA", (card.size[0] + 2 * pad, card.size[1] + 2 * pad), (0, 0, 0, 0))
        shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((pad, pad + 10 * k, pad + card.size[0], pad + card.size[1] + 10 * k),
                                                 radius=r + b, fill=(0, 0, 0, 110))
        shadow = shadow.filter(ImageFilter.GaussianBlur(16 * k))
        canvas = Image.alpha_composite(shadow, canvas)
        canvas.alpha_composite(card, (pad, pad))
        if s.get("rot"):
            canvas = canvas.rotate(s["rot"], resample=Image.BICUBIC, expand=True)
        self.cache[key] = canvas
        return canvas

    def xmark(self, size, p):
        """red X drawn in two strokes, p 0..1"""
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        wdt = max(6, int(size * 0.09))
        m = size * 0.12
        a1 = min(1.0, p * 2)
        a2 = max(0.0, p * 2 - 1)
        if a1 > 0:
            dr.line((m, m, m + (size - 2 * m) * a1, m + (size - 2 * m) * a1), fill=RED + (255,), width=wdt)
        if a2 > 0:
            dr.line((size - m, m, size - m - (size - 2 * m) * a2, m + (size - 2 * m) * a2), fill=RED + (255,), width=wdt)
        return im

    # ---- kinetic text card line
    def card_line(self, ln, bgc):
        key = ("cl", json.dumps(ln, sort_keys=True), bgc)
        if key in self.cache:
            return self.cache[key]
        k, W = self.k, self.W
        size = ln.get("size", 40) * k
        if ln.get("font") in ("display", "caps"):
            return self.card_line2(ln, bgc, key)
        font = self.f("serif", size, 500) if ln.get("font") == "serif" else self.f("sans", size, ln.get("weight", 700))
        dark_bg = sum(bgc) < 300
        cc = col(ln.get("color"), (255, 255, 255) if dark_bg else INK)
        text = ln["text"]
        while self.d.textlength(text, font=font) > W * 0.86 and size > 20 * k:
            size -= 3 * k
            font = self.f("serif", size, 500) if ln.get("font") == "serif" else self.f("sans", size, ln.get("weight", 700))
        tw = self.d.textlength(text, font=font)
        im = Image.new("RGBA", (W, int(size * 1.3)), (0, 0, 0, 0))
        ImageDraw.Draw(im).text(((W - tw) / 2, size * 1.0), text, font=font, fill=cc + (255,), anchor="ls")
        self.cache[key] = im
        return im


def _card_line2(self, ln, bgc, key):
    k, W = self.k, self.W
    size = ln.get("size", 40) * k
    dark_bg = sum(bgc) < 300
    cc = col(ln.get("color"), (255, 255, 255) if dark_bg else INK)
    caps = ln.get("font") == "caps"
    text = ln["text"].upper() if caps else ln["text"]
    tr = size * 0.22 if caps else 0
    while True:
        font = self.f("sans", size, 500) if caps else self.f(os.path.join(FONT_DIR, "Playfair.ttf"), size, ln.get("weight", 600))
        tw = tracked_w(self.d, text, font, tr) if caps else self.d.textlength(text, font=font)
        if tw <= W * 0.86 or size < 20 * k:
            break
        size -= 3 * k
        tr = size * 0.22 if caps else 0
    im = Image.new("RGBA", (W, int(size * 1.3)), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if caps:
        tracked_draw(dr, (W - tw) / 2, size * 1.0, text, font, cc + (255,), tr)
    else:
        dr.text(((W - tw) / 2, size * 1.0), text, font=font, fill=cc + (255,), anchor="ls")
    self.cache[key] = im
    return im


Gfx.card_line2 = _card_line2


# ------------------------------------------------------------------ compositing helpers
def comp(bg, fg, a):
    """bg, fg uint8 HxWx3, a float32 HxW in 0..1"""
    a3 = a[..., None]
    return (bg.astype(np.float32) * (1 - a3) + fg.astype(np.float32) * a3).astype(np.uint8)


def paste_rgba(frame, im, x, y, alpha=1.0, scale=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.size[0] * scale)), max(1, int(im.size[1] * scale))), Image.BILINEAR)
        x -= (im.size[0] - im.size[0] / scale) / 2
        y -= (im.size[1] - im.size[1] / scale) / 2
    blend(frame, im, x, y, alpha)


def leak_image(W, H, color, corner):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = {"tl": (0, 0), "tr": (W, 0), "bl": (0, H), "br": (W, H), "c": (W / 2, H / 2)}.get(corner, (W, 0))
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / math.hypot(W, H)
    g = np.clip(1.25 - d * 1.6, 0, 1) ** 1.6
    return (g[..., None] * np.array(color, np.float32)[None, None, :])


# ------------------------------------------------------------------ render
def stage_render(a):
    cues = json.load(open(a.cues))
    words, tr = load_words(a.workdir, cues)
    trimmed = os.path.join(a.workdir, "trimmed.mp4")
    W, H, fps, dur = probe(trimmed)
    k = W / 720.0
    g = Gfx(W, H, cues)
    notes = []

    # ---- shots
    shots, last = [], 0.0
    for s in cues.get("shots", []):
        t0 = when(words, s, last, key_t="t", key_on="from")
        if t0 is None:
            notes.append(f"Shot '{s.get('from')}' skipped: phrase not found after {last:.1f}s.")
            continue
        shots.append(dict(s, _t0=t0))
        last = t0
    shots.sort(key=lambda s: s["_t0"])
    if not shots or shots[0]["_t0"] > 0.01:
        shots.insert(0, {"layout": "talk", "_t0": 0.0})
    for i, s in enumerate(shots):
        nxt = shots[i + 1]["_t0"] if i + 1 < len(shots) else dur
        t1 = when(words, s, s["_t0"], key_t="t_end", key_on="until", end=True)
        s["_t1"] = min(nxt, t1) if t1 is not None else nxt
        if s["_t1"] < nxt - 0.05:      # gap after an 'until' -> back to plain talk
            shots.insert(i + 1, {"layout": "talk", "_t0": s["_t1"], "_t1": nxt, "_auto": True})
        imgs = s.get("images") or ([s["image"]] if s.get("image") else [])
        if s.get("bg"):
            imgs = [s["bg"]] + imgs
        miss = [p for p in imgs if not os.path.exists(p)]
        if miss:
            notes.append(f"Shot at {s['_t0']:.1f}s: missing {miss}; shown as plain talk.")
            s["layout"] = "talk"
            imgs = []
        s["_media"] = [Media(p, s.get("focus", (0.5, 0.5))) for p in imgs]
    shots.sort(key=lambda s: s["_t0"])
    kb_cycle = ["in", "out", "left", "in", "right", "out"]
    for i, s in enumerate(shots):
        s.setdefault("kb", kb_cycle[i % len(kb_cycle)])

    def shot_at(t):
        for s in reversed(shots):
            if s["_t0"] <= t + 1e-6:
                return s
        return shots[0]

    # zoom level for talking shots: alternate 1.0 / zoom, smooth ease in 0.45 s
    zl = cues.get("zoom", 1.12)
    zt, toggle, lastz = [], 0, -9
    for s in shots:
        if s.get("layout", "talk") in ("talk", "full", "top", "split"):
            seg_t = s["_t0"]
            while seg_t < s["_t1"] - 0.6:
                if seg_t - lastz >= 1.2:
                    zt.append((seg_t, zl if toggle % 2 else 1.0))
                    toggle += 1
                    lastz = seg_t
                seg_t += cues.get("zoom_every", 3.6)
    zt = zt or [(0.0, 1.0)]

    def zoom_at(t):
        idx = max([i for i, x in enumerate(zt) if x[0] <= t] or [0])
        cur = zt[idx][1]
        if idx == 0:
            return cur
        prev = zt[idx - 1][1]
        return prev + (cur - prev) * ease((t - zt[idx][0]) / cues.get("zoom_dur", 0.45))

    # ---- captions
    chunks = caption_chunks(words, cues)
    trans = cues.get("translations", {})
    if isinstance(trans, list):
        trans = {chunk_text(c): (trans[i] if i < len(trans) else "") for i, c in enumerate(chunks)}
    missing_tr = [chunk_text(c) for c in chunks if trans and chunk_text(c) not in trans]
    if trans and missing_tr:
        notes.append(f"{len(missing_tr)} caption chunks have no translation (shown single-line), e.g. '{missing_tr[0]}'.")
    cap_states = []
    for ci, c in enumerate(chunks):
        end_all = chunks[ci + 1][0][1] if ci + 1 < len(chunks) else dur
        cap_states.append((c[0][1], min(c[-1][2] + 0.35, end_all, dur), c, trans.get(chunk_text(c), "")))

    # ---- header
    hdr = cues.get("header")
    hdr_im, hdr_end = None, 0.0
    if hdr:
        hdr_im = g.header(hdr)
        te = when(words, hdr, 0.0, key_t="t_end", key_on="until", end=True)
        hdr_end = te if te is not None else hdr.get("dur", 6.0)

    # ---- pops
    pops, last = [], 0.0
    for p in cues.get("pops", []):
        t0 = when(words, p, last)
        if t0 is None:
            t0 = when(words, {"on": p["text"]}, last)
        if t0 is None:
            notes.append(f"Pop '{p['text']}' skipped: phrase not found after {last:.1f}s.")
            continue
        te = when(words, p, t0, key_t="t_end", key_on="until", end=True)
        if te is None:
            n_on = p.get("on", p["text"])
            e_on = when(words, {"on": n_on}, t0 - 0.01, end=True) or t0 + 0.6
            te = max(e_on + p.get("hold", 0.6), t0 + p.get("min_dur", 1.2))
        if p.get("dur"):
            te = t0 + p["dur"]
        if not p.get("cross_shots"):       # a pop ends when the picture changes
            nxt = [s_["_t0"] for s_ in shots if s_["_t0"] > t0 + 0.05]
            if nxt:
                te = min(te, nxt[0] - 0.22)
        pops.append((t0, te, p, g.pop(p)))
        last = t0
    # ---- stickers
    stickers, last = [], 0.0
    for s in cues.get("stickers", []):
        if not os.path.exists(s.get("image", "")):
            notes.append(f"Sticker {s.get('image')} missing, skipped.")
            continue
        t0 = when(words, s, last)
        if t0 is None:
            notes.append(f"Sticker '{s.get('on')}' skipped: phrase not found.")
            continue
        te = when(words, s, t0, key_t="t_end", key_on="until", end=True)
        te = te if te is not None else t0 + s.get("dur", 2.5)
        tx = when(words, s, t0 - 0.01, key_t="x_t", key_on="x_on") if (s.get("x_on") or s.get("x_t")) else None
        stickers.append((t0, te, s, g.sticker(s), tx))
        last = t0
    # ---- cta
    cta = cues.get("cta")
    cta_t = None
    if cta:
        cta_t = when(words, cta, 0.0)
        if cta_t is None:
            cta_t = max(0.0, dur - cta.get("dur", 3.0))
        cta_im = g.pop(dict(cta, style=cta.get("style", "display"), size=cta.get("size", 84)))

    # ---- transitions (at shot starts)
    leaks = {}
    trans_pts = [(s["_t0"], s.get("tr", "cut"), s) for s in shots if s["_t0"] > 0.05 and not s.get("_auto")]

    # ---- matte
    need_matte = any(s.get("layout", "talk") in ("top", "full", "split") or s.get("bg") for s in shots) or \
        any(p.get("behind") for _, _, p, _ in pops)
    alpha_path = os.path.join(a.workdir, "alpha.mkv")
    if need_matte and not os.path.exists(alpha_path):
        raise SystemExit("This cue sheet needs the person matte. Run: story_edit.py matte WORKDIR")
    adec, mw, mh = None, 0, 0
    if need_matte:
        mw, mh = probe(alpha_path)[:2]

    # ---- range / preview frames
    t_from, t_to = (a.t_from or 0.0), (a.t_to or dur)
    sel = [float(x) for x in a.frames.split(",")] if a.frames else None
    if sel:
        t_from, t_to = max(0, min(sel) - 0.4), min(dur, max(sel) + 0.4)
    ss = ["-ss", f"{t_from:.3f}"] if t_from > 0 else []
    grade = cues.get("grade")
    dcmd = ["ffmpeg", "-v", "error"] + ss + ["-i", trimmed, "-t", f"{t_to - t_from:.3f}"]
    if grade:
        dcmd += ["-vf", grade]
    dec = subprocess.Popen(dcmd + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if need_matte:
        adec = subprocess.Popen(["ffmpeg", "-v", "error"] + ss + ["-i", alpha_path, "-t", f"{t_to - t_from:.3f}",
                                 "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    enc = None
    if not sel:
        tmp_out = a.output + ".tmp.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", f"{fps:.3f}", "-i", "-"] + ss + ["-t", f"{t_to - t_from:.3f}", "-i", trimmed,
                               "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", tmp_out],
                               stdin=subprocess.PIPE)
    cy = cues.get("zoom_center_y", 0.42)
    cap_y_default = cues.get("caption_y", 0.70)
    n0 = int(round(t_from * fps))
    n, fsz = 0, W * H * 3
    prev_out = None
    sel_left = sorted(sel) if sel else None
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        t = (n0 + n) / fps
        me = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        al = None
        if adec:
            ab = adec.stdout.read(mw * mh)
            if len(ab) == mw * mh:
                al = cv2.resize(np.frombuffer(ab, np.uint8).reshape(mh, mw), (W, H), interpolation=cv2.INTER_LINEAR)
        n += 1
        if sel_left is not None:
            if not sel_left:
                break
            if abs(t - sel_left[0]) > 0.5 / fps:
                continue
        s = shot_at(t)
        lay = s.get("layout", "talk")
        lt = t - s["_t0"]
        sd = s["_t1"] - s["_t0"]
        # zoom him (and his matte) together
        z = zoom_at(t) * s.get("zoom", 1.0)
        if lay in ("talk", "top", "full", "split") and z > 1.0005:
            x0 = (W - W / z) / 2
            y0 = min(max(0.0, H * cy - H / (2 * z)), H - H / z)
            M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
            me = cv2.warpAffine(me, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if al is not None:
                al = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        af = None if al is None else al.astype(np.float32) / 255.0
        if af is not None and cues.get("matte_clean", True):
            # tighten the soft edge so the bright car window does not bleed in as a halo
            af = np.clip((af - 0.2) / 0.75, 0, 1)
            af = cv2.erode(af, np.ones((3, 3), np.uint8), iterations=1)
            af = cv2.GaussianBlur(af, (0, 0), 0.9)
            fw_ = int(W * 0.10)
            af[:, :fw_] *= np.linspace(0, 1, fw_, dtype=np.float32)[None, :] ** 1.4
        media = s["_media"]

        behind = [(t0, te, p, im) for (t0, te, p, im) in pops if p.get("behind") and t0 <= t < te + 0.2]
        front = [(t0, te, p, im) for (t0, te, p, im) in pops if not p.get("behind") and t0 <= t < te + 0.2]

        def draw_pops(fr, lst, occ=None):
            occ = af if occ is None else occ
            for t0, te, p, im in lst:
                if p.get("behind") and occ is not None and "_chk" not in p and t >= t0 + 0.25:
                    p["_chk"] = 1
                    y_ = int(H * p.get("y", 0.30) - im.size[1] / 2)
                    ta = np.asarray(im)[..., 3] > 128
                    y0_, y1_ = max(0, y_), min(H, y_ + im.size[1])
                    ta = ta[y0_ - y_:y1_ - y_]
                    cov = float((occ[y0_:y1_][ta] > 0.5).mean()) if ta.any() else 0
                    if cov > 0.35:
                        notes.append(f"Pop '{p['text']}' at {t0:.1f}s is {cov:.0%} hidden behind him: move it (y) or put it in front.")
                pp = (t - t0) / 0.22
                sc = 0.75 + 0.25 * out_back(pp) if p.get("anim", "pop") == "pop" else 1.0
                fade = min(1.0, pp * 1.5) * (1.0 if t < te else max(0.0, 1 - (t - te) / 0.2))
                y = H * p.get("y", 0.30) - im.size[1] / 2
                if p.get("style") == "display" and not p.get("behind") and p.get("scrim", True):
                    bh_ = int(im.size[1] * 1.9)
                    yy_ = np.linspace(-1, 1, bh_)
                    band_ = np.zeros((bh_, W, 4), np.uint8)
                    band_[..., :3] = (6, 10, 28)
                    band_[..., 3] = (p.get("scrim_alpha", 205) * np.exp(-(yy_ ** 2) / 0.25))[:, None].astype(np.uint8)
                    blend(fr, Image.fromarray(band_, "RGBA"), 0, y + im.size[1] / 2 - bh_ / 2, fade)
                paste_rgba(fr, im, (W - im.size[0]) / 2, y, fade, sc)

        # -------- background layer + him
        if lay == "card":
            bgc = col(s.get("color"), PAPER)
            fr = np.empty((H, W, 3), np.uint8)
            fr[:] = bgc
            lines = s.get("lines", [])
            shown = []
            for ln in lines:
                lt0 = when(words, ln, s["_t0"] - 0.01) if (ln.get("on") or ln.get("t") is not None) else s["_t0"]
                if lt0 is None:
                    lt0 = s["_t0"]
                if t >= lt0:
                    shown.append((ln, lt0))
            gap = 14 * k
            ims = [g.card_line(ln, bgc) for ln, _ in shown]
            tot = sum(im.size[1] for im in ims) + gap * max(0, len(ims) - 1)
            y = H * s.get("y", 0.46) - tot / 2
            for (ln, lt0), im in zip(shown, ims):
                pp = ease((t - lt0) / 0.25)
                blend(fr, im, 0, y + (1 - pp) * 26 * k, pp)
                y += im.size[1] + gap
        elif lay == "cutaway" and media:
            fr = media[0].frame(lt, W, H, s["kb"], sd, s.get("kb_amt", 0.08))
            fr = fr.copy()
        else:
            if lay == "full" and media:
                bgi = media[0].frame(lt, W, H, s["kb"], sd, s.get("kb_amt", 0.06)).astype(np.float32)
                bgi = (bgi * s.get("bg_dim", 0.92)).astype(np.uint8)
                sc = s.get("scale", 0.68)
                if af is None:
                    fr = bgi
                elif sc >= 0.999:
                    fr = bgi.copy()
                    draw_pops(fr, behind)
                    fr = comp(fr, me, af)
                else:
                    fw, fh = int(W * sc), int(H * sc)
                    small = cv2.resize(me, (fw, fh), interpolation=cv2.INTER_AREA)
                    sa = cv2.resize(af, (fw, fh), interpolation=cv2.INTER_AREA)
                    xc = s.get("x", 0.70)   # AJ rule: cut-out always bottom-right
                    px = int(W * xc - fw / 2)
                    py = H - fh + int(H * s.get("y_off", 0.0))
                    fr = bgi.copy()
                    x0, x1 = max(0, px), min(W, px + fw)
                    y0, y1 = max(0, py), min(H, py + fh)
                    occ = np.zeros((H, W), np.float32)
                    occ[y0:y1, x0:x1] = sa[y0 - py:y1 - py, x0 - px:x1 - px]
                    draw_pops(fr, behind, occ)
                    reg = fr[y0:y1, x0:x1]
                    fr[y0:y1, x0:x1] = comp(reg, small[y0 - py:y1 - py, x0 - px:x1 - px],
                                            sa[y0 - py:y1 - py, x0 - px:x1 - px])
            elif lay in ("top", "split") and media and af is not None:
                fr = me.copy()
                th = int(H * s.get("top_h", 0.46))
                if s.get("fit", "band") == "band":
                    if len(media) == 1:
                        band = media[0].frame(lt, W, th, s["kb"], sd, s.get("kb_amt", 0.06)).astype(np.float32)
                        fd = int(th * s.get("fade", cues.get("band_fade", 0.38)))
                        ramp = np.ones(th, np.float32)
                        if fd > 0:
                            ramp[th - fd:] = (1 - np.linspace(0, 1, fd, dtype=np.float32)) ** 1.6
                        r3 = ramp[:, None, None]
                        fr[:th] = (band * r3 + fr[:th].astype(np.float32) * (1 - r3)).astype(np.uint8)
                    else:
                        # two or more pictures side by side (stacked if 'stack')
                        nmd = len(media)
                        if s.get("stack"):
                            hh = th // nmd
                            for i, m in enumerate(media):
                                fr[i * hh:(i + 1) * hh if i < nmd - 1 else th] = \
                                    m.frame(lt, W, (hh if i < nmd - 1 else th - i * hh), s["kb"], sd, 0.05)
                        else:
                            ww = W // nmd
                            for i, m in enumerate(media):
                                w_ = ww if i < nmd - 1 else W - i * ww
                                fr[:th, i * ww:i * ww + w_] = m.frame(lt, w_, th, s["kb"], sd, 0.05)
                    if s.get("bottom"):
                        bh = int(H * s.get("bottom_h", 0.22))
                        bm = Media(s["bottom"])
                        fr[H - bh:] = bm.frame(lt, W, bh, "in", sd, 0.05)
                else:   # 'cards': photos as tilted white-border cards over his room
                    for i, m in enumerate(media):
                        spec = {"image": m.path, "w": s.get("card_w", 0.56), "rot": [-4, 3, -2][i % 3],
                                "h": s.get("card_h", 0.24)}
                        im = g.sticker(spec)
                        pp = (t - s["_t0"] - i * 0.35) / 0.3
                        if pp <= 0:
                            continue
                        xs = [0.32, 0.68, 0.5][i % 3] if len(media) > 1 else 0.5
                        ys = [0.17, 0.25, 0.33][i % 3] if len(media) > 1 else 0.2
                        paste_rgba(fr, im, W * xs - im.size[0] / 2, H * ys - im.size[1] / 2,
                                   min(1.0, pp), 0.85 + 0.15 * out_back(pp))
                draw_pops(fr, behind)
                fr = comp(fr, me, af)       # his head pops over the picture
            else:
                fr = me
                if s.get("bg") and media and af is not None:
                    bgi = media[0].frame(lt, W, H, s["kb"], sd, 0.05)
                    bgi = cv2.GaussianBlur(bgi, (0, 0), s.get("bg_blur", 0) * k) if s.get("bg_blur") else bgi
                    fr = bgi.copy()
                    draw_pops(fr, behind)
                    fr = comp(fr, me, af)
                elif behind and af is not None:
                    fr = me.copy()
                    draw_pops(fr, behind)
                    fr = comp(fr, me, af)
                else:
                    fr = me.copy()
                    draw_pops(fr, behind)

        # -------- transitions into this shot
        for tt, kind, sp in trans_pts:
            if kind == "flash" and abs(t - tt) < 0.22:
                key = sp.get("tr_corner", "tr")
                if key not in leaks:
                    leaks[key] = leak_image(W, H, col(sp.get("tr_color"), (255, 150, 70)), key)
                amt = (1 - abs(t - tt) / 0.22) ** 1.5 * 0.95
                fr = np.clip(fr.astype(np.float32) + leaks[key] * amt + 40 * amt, 0, 255).astype(np.uint8)
            elif kind == "whip" and 0 <= t - tt < 0.2:
                p = 1 - (t - tt) / 0.2
                ksz = int(1 + 90 * k * p) | 1
                kern = np.zeros((1, ksz), np.float32)
                kern[0, :] = 1.0 / ksz
                fr = cv2.filter2D(fr, -1, kern)
                sh_ = int(W * 0.18 * p * p)
                if sh_:
                    fr = np.roll(fr, -sh_, axis=1)
            elif kind == "zoom" and 0 <= t - tt < 0.3:
                p = 1 - ease((t - tt) / 0.3)
                zz = 1 + 0.25 * p
                M = np.float32([[zz, 0, (1 - zz) * W / 2], [0, zz, (1 - zz) * H / 2]])
                fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
                if p > 0.1:
                    fr = cv2.GaussianBlur(fr, (0, 0), 6 * p * k)
            elif kind == "fade" and 0 <= t - tt < 0.25 and prev_out is not None:
                p = (t - tt) / 0.25
                fr = (fr.astype(np.float32) * p + prev_out.astype(np.float32) * (1 - p)).astype(np.uint8)

        # -------- front layers
        draw_pops(fr, front)
        for t0, te, sp, im, tx in stickers:
            if t0 <= t < te + 0.2:
                pp = (t - t0) / 0.28
                fade = min(1.0, pp * 1.6) * (1.0 if t < te else max(0.0, 1 - (t - te) / 0.2))
                x = W * sp.get("x", 0.5) - im.size[0] / 2
                y = H * sp.get("y", 0.24) - im.size[1] / 2 + (1 - ease(pp)) * 60 * k
                paste_rgba(fr, im, x, y, fade, 0.9 + 0.1 * out_back(pp))
                if tx is not None and t >= tx:
                    sz = int(min(im.size) * 0.8)
                    blend(fr, g.xmark(sz, min(1.0, (t - tx) / 0.3)), W * sp.get("x", 0.5) - sz / 2,
                          H * sp.get("y", 0.24) - sz / 2, fade)
        stk_boxes = []
        for t0, te, sp, im, tx in stickers:
            if t0 <= t < te + 0.2:
                cy_ = H * sp.get("y", 0.24)
                stk_boxes.append((cy_ - im.size[1] / 2, cy_ + im.size[1] / 2))
        if hdr_im is not None and t < hdr_end + 0.25:
            fade = 1.0 if t < hdr_end else max(0.0, 1 - (t - hdr_end) / 0.25)
            if "_hscr" not in hdr:
                hh_ = int(H * hdr.get("y", 0.125) + hdr_im.size[1] + 120 * k)
                sc_ = np.zeros((hh_, W, 4), np.uint8)
                sc_[..., :3] = (6, 10, 28)
                sc_[..., 3] = (190 * (1 - np.linspace(0, 1, hh_)) ** 1.3)[:, None].astype(np.uint8)
                hdr["_hscr"] = Image.fromarray(sc_, "RGBA")
            blend(fr, hdr["_hscr"], 0, 0, fade)
            blend(fr, hdr_im, 0, H * hdr.get("y", 0.125), fade)
        show_caps = s.get("captions", lay != "card") and cues.get("captions", True)
        if any(p.get("hide_caption", True) for t0, te, p, im in pops if t0 <= t < te + 0.2):
            show_caps = False       # a pop word replaces the caption while it is on screen
        if cta and cta_t is not None and t >= cta_t:
            pp = (t - cta_t) / 0.25
            paste_rgba(fr, cta_im, (W - cta_im.size[0]) / 2, H * cta.get("y", 0.80) - cta_im.size[1] / 2,
                       min(1.0, pp * 1.5), 0.8 + 0.2 * out_back(pp))
            if cta.get("hide_captions", True):
                show_caps = False
        if show_caps and stk_boxes:
            cyc = H * s.get("cap_y", cap_y_default)
            if any(a_ - 40 * k < cyc < b_ + 40 * k for a_, b_ in stk_boxes):
                show_caps = False       # never print the caption across a sticker
        if show_caps:
            for (c0, c1, c, trl) in cap_states:
                if c0 <= t < c1:
                    act = 0
                    for i, w in enumerate(c):
                        if w[1] <= t + 0.03:
                            act = i
                    im = g.caption(c, act, trl)
                    if s.get("cap_y") is not None:
                        cyy = s["cap_y"]
                    elif lay == "full" and s.get("scale", 0.68) < 0.99:
                        # just above his head: head top measured from the matte once per shot
                        if "_head" not in s:
                            ht = 0.25
                            if al is not None:
                                rows = np.where((al[:, ::8] > 128).any(axis=1))[0]
                                ht = rows[0] / H if len(rows) else 0.25
                            sc_ = s.get("scale", 0.68)
                            s["_head"] = 1 - (1 - ht) * sc_ + s.get("y_off", 0.0)
                        cyy = max(0.2, s["_head"] - 0.075)
                    else:
                        cyy = cap_y_default
                    blend(fr, im, (W - im.size[0]) / 2, H * cyy - im.size[1] / 2, 1.0)
                    break
        prev_out = fr
        if sel_left is not None:
            p = os.path.join(os.path.dirname(os.path.abspath(a.output)) or ".", f"frame_{sel_left[0]:06.2f}.jpg")
            Image.fromarray(fr).save(p, quality=88)
            print("frame", p)
            sel_left.pop(0)
            continue
        enc.stdin.write(fr.tobytes())
    if enc:
        enc.stdin.close()
        enc.wait()
    for p_ in (dec, adec):
        if p_:
            p_.stdout.close()
            p_.kill()
    if enc:
        shutil.move(a.output + ".tmp.mp4", a.output)
        print(f"Rendered {a.output}: {n} frames, {n / fps:.1f}s, {W}x{H}")
    print(f"Shots: {len(shots)}; avg {dur / max(1, len(shots)):.1f}s per shot")
    for m in notes:
        print("NOTE:", m)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    m = sp.add_parser("matte")
    m.add_argument("workdir")
    m.add_argument("--downsample", type=float, default=0.25)
    c = sp.add_parser("chunks")
    c.add_argument("workdir"); c.add_argument("cues")
    r = sp.add_parser("render")
    r.add_argument("workdir"); r.add_argument("cues"); r.add_argument("output")
    r.add_argument("--from", dest="t_from", type=float); r.add_argument("--to", dest="t_to", type=float)
    r.add_argument("--frames")
    a = p.parse_args()
    {"matte": stage_matte, "chunks": stage_chunks, "render": stage_render}[a.cmd](a)
```

## Engine: /tmp/reels/reels_edit.py (stage 1 + shared helpers, tested)

```python
#!/usr/bin/env python3
"""
reels_edit.py - stage 1 for AJ's reels: silence trim, Whisper transcript, trimmed.mp4,
plus the text/compositing helpers story_edit.py imports.

  python3 reels_edit.py transcribe IN.mp4 WORKDIR [--lang id] [--script script.txt] [--noise-db -32]
"""
import sys, os, re, json, subprocess, argparse, difflib, shutil, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ASR_DIR = os.environ.get("ASR_DIR", "/tmp/asr")

NAVY = (23, 37, 84)


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def probe(path):
    out = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
              "stream=width,height,r_frame_rate:format=duration", "-of", "json", path]).stdout
    d = json.loads(out)
    s = d["streams"][0]
    n, m = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(n) / float(m), float(d["format"]["duration"])


def norm(w):
    return re.sub(r"[^a-z0-9]+", "", w.lower())


# ================================================================ STAGE 1
def speech_segments(wav, dur, noise_db=-32, min_sil=0.38, pad=0.10):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af",
                        f"silencedetect=noise={noise_db}dB:d={min_sil}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else dur
        sil.append((max(0.0, s), min(dur, e)))
    segs, cur = [], 0.0
    for s, e in sil:
        if s - cur > 0.15:
            segs.append([cur, s])
        cur = e
    if dur - cur > 0.15:
        segs.append([cur, dur])
    segs = [[max(0, a - pad), min(dur, b + pad)] for a, b in segs]
    merged = []
    for a, b in segs:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out = []
    for a, b in merged:
        n = max(1, math.ceil((b - a) / 26.0))
        step = (b - a) / n
        for i in range(n):
            out.append([a + i * step, a + (i + 1) * step])
    return out


def run_whisper(wavs, lang):
    b = [d for d in os.listdir(ASR_DIR) if d.startswith("sherpa-onnx-v")][0]
    m = os.path.join(ASR_DIR, "sherpa-onnx-whisper-small")
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(ASR_DIR, b, "lib"))
    cmd = [os.path.join(ASR_DIR, b, "bin", "sherpa-onnx-offline"),
           f"--whisper-encoder={m}/small-encoder.int8.onnx",
           f"--whisper-decoder={m}/small-decoder.int8.onnx",
           f"--tokens={m}/small-tokens.txt", f"--whisper-language={lang}",
           "--whisper-task=transcribe", f"--num-threads={os.cpu_count() or 2}"] + wavs
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    texts = []
    for line in r.stdout.splitlines() + r.stderr.splitlines():
        line = line.strip()
        if line.startswith('{"lang"'):
            texts.append(json.loads(line)["text"].strip())
    if len(texts) != len(wavs):
        raise SystemExit(f"Transcription failed: expected {len(wavs)} results, got {len(texts)}.\n{r.stderr[-800:]}")
    return texts


def spread(words, a, b):
    wts = [max(2, len(re.sub(r"[^\w]", "", w))) + (3 if re.search(r"[,.!?]$", w) else 0) for w in words]
    tot = sum(wts) or 1
    t, out = a, []
    for w, wt in zip(words, wts):
        d = (b - a) * wt / tot
        out.append([w, t, t + d])
        t += d
    return out


def clean_script(path):
    txt = open(path, encoding="utf-8").read()
    txt = re.sub(r"\[[^\]]*\]", " ", txt)
    txt = re.sub(r"[—–]{1,2}\s*$", " ", txt, flags=re.M)
    return txt.split()


def correct_with_script(words, script_words):
    a = [norm(w[0]) for w in words]
    b = [norm(w) for w in script_words]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                out.append([script_words[j1 + k], words[i1 + k][1], words[i1 + k][2]])
        elif tag == "replace":
            t0, t1 = words[i1][1], words[i2 - 1][2]
            if (i2 - i1) == (j2 - j1):
                for k in range(i2 - i1):
                    out.append([script_words[j1 + k], words[i1 + k][1], words[i1 + k][2]])
            elif (j2 - j1) <= 2 * (i2 - i1) and (i2 - i1) <= 2 * (j2 - j1):
                out.extend(spread(script_words[j1:j2], t0, t1))
            else:
                out.extend([list(w) for w in words[i1:i2]])
        elif tag == "delete":
            out.extend([list(w) for w in words[i1:i2]])
    return out


def cut_segments(src, segs, out, workdir, fps):
    """memory-light cut: encode each piece separately, then concat demuxer"""
    pdir = os.path.join(workdir, "pieces"); os.makedirs(pdir, exist_ok=True)
    lst = []
    for i, (s, e) in enumerate(segs):
        p = os.path.join(pdir, f"p{i:03d}.mp4")
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", src, "-t", f"{e - s:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", f"{fps:.3f}",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", p])
        lst.append(p)
    with open(os.path.join(pdir, "list.txt"), "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in lst)
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(pdir, "list.txt"),
        "-c", "copy", "-movflags", "+faststart", out])
    shutil.rmtree(pdir)


def stage_transcribe(a):
    os.makedirs(a.workdir, exist_ok=True)
    W, H, fps, dur = probe(a.input)
    wav = os.path.join(a.workdir, "audio.wav")
    sh(["ffmpeg", "-v", "error", "-y", "-i", a.input, "-vn", "-ac", "1", "-ar", "16000", wav])
    segs = speech_segments(wav, dur, noise_db=a.noise_db)
    if not segs:
        raise SystemExit("No speech found in the video (audio may be silent).")
    wavs = []
    for i, (s, e) in enumerate(segs):
        p = os.path.join(a.workdir, f"seg{i:03d}.wav")
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", wav, p])
        wavs.append(p)
    texts = run_whisper(wavs, a.lang)

    json.dump({"segments": segs, "texts": texts}, open(os.path.join(a.workdir, "segtexts.json"), "w"), ensure_ascii=False, indent=1)
    words, off = [], 0.0
    for (s, e), txt in zip(segs, texts):
        toks = [x for x in txt.split() if re.search(r"\w", x)]
        if toks:
            for w, t0, t1 in spread(toks, 0.0, e - s):
                words.append([w, off + t0, off + t1])
        off += e - s
    if a.script:
        words = correct_with_script(words, clean_script(a.script))

    trimmed = os.path.join(a.workdir, "trimmed.mp4")
    cut_segments(a.input, segs, trimmed, a.workdir, fps)   # one piece at a time: one big filter graph ran out of memory on 60+ cuts
    tdur = probe(trimmed)[3]
    for p in wavs:
        os.remove(p)
    json.dump({"source_duration": dur, "trimmed_duration": tdur, "fps": fps, "size": [W, H],
               "segments": segs,
               "words": [[w, round(t0, 3), round(t1, 3)] for w, t0, t1 in words]},
              open(os.path.join(a.workdir, "transcript.json"), "w"), ensure_ascii=False, indent=1)
    print(f"Source {dur:.1f}s -> trimmed {tdur:.1f}s, {len(words)} words")
    print(" ".join(w[0] for w in words))


# ================================================================ STAGE 2
def make_chunks(words, max_words=3, max_chars=22, gap=0.28):
    chunks, cur = [], []
    for i, x in enumerate(words):
        w, t0, t1 = x[0], x[1], x[2]
        cur.append(list(x))
        nxt = words[i + 1] if i + 1 < len(words) else None
        end_p = bool(re.search(r"[,.!?;:]$", w))
        too_long = len(cur) >= max_words or len(" ".join(x[0] for x in cur)) >= max_chars
        gap_next = nxt is not None and nxt[1] - t1 > gap
        if end_p or too_long or gap_next or nxt is None:
            chunks.append(cur)
            cur = []
    out = []
    for c in chunks:
        if out and len(c) == 1 and len(out[-1]) < max_words and not re.search(r"[.!?]$", out[-1][-1][0]) \
                and c[0][1] - out[-1][-1][2] < gap:
            out[-1].extend(c)
        else:
            out.append(c)
    return out


def display(w):
    return re.sub(r"[,.;:]+$", "", w)


FONT_DIR = os.environ.get("FONT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"))
ACCENT = (255, 176, 120)


def vfont(path, size, wght):
    f = ImageFont.truetype(path, int(size))
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def tracked_w(d, s, f, tr):
    return sum(d.textlength(ch, font=f) for ch in s) + tr * (len(s) - 1)


def tracked_draw(d, x, y, s, f, fill, tr, anchor="ls"):
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor=anchor)
        x += d.textlength(ch, font=f) + tr


def shadowed(size, draw_fn, blur, dy, alpha=150):
    """draw_fn(draw, dx, dy, colorfn) paints text; returns RGBA with soft shadow underneath"""
    sh = Image.new("RGBA", size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), 0, dy, lambda c: (8, 14, 40, int(c[3] * alpha / 255)))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    top = Image.new("RGBA", size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(top), 0, 0, lambda c: c)
    return Image.alpha_composite(sh, top)


def blend(frame, im, x, y, alpha=1.0):
    """alpha-composite a PIL RGBA image onto a uint8 HxWx3 numpy frame in place"""
    H, W = frame.shape[:2]
    iw, ih = im.size
    x0, y0 = max(0, int(x)), max(0, int(y))
    x1, y1 = min(W, int(x) + iw), min(H, int(y) + ih)
    if x1 <= x0 or y1 <= y0:
        return
    sub = np.asarray(im)[y0 - int(y):y1 - int(y), x0 - int(x):x1 - int(x)]
    a = (sub[..., 3:4].astype(np.float32) / 255.0) * alpha
    reg = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (reg * (1 - a) + sub[..., :3].astype(np.float32) * a).astype(np.uint8)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    t = sp.add_parser("transcribe")
    t.add_argument("input"); t.add_argument("workdir")
    t.add_argument("--lang", default="id"); t.add_argument("--script")
    t.add_argument("--noise-db", type=float, default=-32)
    a = p.parse_args()
    stage_transcribe(a)
```
``````

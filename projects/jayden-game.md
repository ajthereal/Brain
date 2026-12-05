---
type: project
status: active
updated: 2026-12-05
summary: Father-son game "The Boss Rooms" with Jayden: Game Studio (design tutorial, done to M4 tools) and the mini-engine (E0 in progress). Master docs live in repo ajthereal/game-studio.
aliases: [Jayden game, Game Studio, game-studio, The Boss Rooms, mini-engine, our game]
links: ["[[future-ideas]]"]
---
# Jayden's game — The Boss Rooms

> AJ and Jayden make and publish a finished 2D action game together. Jayden is Game Designer (learns design, not code); AJ is Producer; Claude is PM and dev (plans and checks; Sonnet agents write code).
> Everything is built in the browser for iPad (no Mac, no Unity/Godot).
> This note is a pointer. The repo holds the truth; do not copy the spec here.

## Now
- Status 5 Dec 2026: Studio tools S1–S4 done (questions, game doc, sketchbook, dev requests, tuning + test room, level editor, boss cards, economy calculator). Jayden locked all 72 design questions M0–M7. Milestones marked done in the Studio: M0, M1 (AJ marks M2, M3 to unlock boss cards and economy).
- Building now: **mini-engine** (AJ's name; "mini-Unity"), milestone E0 — Roadmap screen in the Studio and the mockup of World map + Build & Play (Design artifact https://claude.ai/artifact/3Z1yy9YLsZmMj1197gyV3z). Waiting for AJ to approve the direction, then E1 (build 0.1: title → tutorial → Varr camp → Fallen general).
- Art: AJ wants AI art tools Jayden can use. Options found: Retro Diffusion and PixelLab (both have MCP servers; paid credits). Not decided (roadmap E5.1).

## How to resume in a new chat
1. Read this note.
2. Clone `ajthereal/game-studio` (public; GitHub Pages at ajthereal.github.io/game-studio). Read `CLAUDE.md`, `SPEC.md`, then `content/roadmap.json` (every feature with done / building / next / planned).
3. Jayden's answers, levels, bosses, economy, playtests and dev requests: Google Sheet "Game Studio Data" (id 1SQ782uD9e4pzeCQ5RraibYeOuZknGI2kZKhze0tBOfk), append-only, latest row per id wins. Read it with the Google Sheets connector.
4. Then ask AJ what's next, or continue the roadmap item marked "building" / "next".

## Detail
- Working rules: plain HTML/CSS/JS, no build step; Phaser 3 for the game; English UI; never fail silently; no AI features inside the Studio (AI art made outside the Studio may be allowed later — decide with AJ); public repo, so no token, Apps Script URL, Sheet ID or folder ID in it.
- Every build: Sonnet agent writes code, Claude runs the Playwright tests in `?mock=1` and looks at screenshots before pushing; Claude updates `content/roadmap.json` statuses in the same commit.
- Session rhythm: about 2 hours a week with Jayden on his iPad. Plan: play the newest build first, design, dev requests at the end; Claude builds before the next session.
- Version plan: 0.1 tutorial → camp → Fallen general; 0.2 forest, Forest fly, web kunais; 0.3 hub and shop; 1.0 full game for Dominic and friends (itch.io, pay what you want). Parked: Area 4, the cliff of vines.
- Graphify was considered for memory and not used: the repo's CLAUDE.md + SPEC.md + roadmap already give a new chat full context.

## Log
- 2026-12-05 — Note created. Level editor, boss cards and economy calculator shipped; all M0–M7 questions locked; mini-engine roadmap (E0–E7) written; mockup made.
- 2026-12-04 — Repo ajthereal/game-studio created; Studio Phase 1 and M1 game feel built; Jayden's 3 dev requests built.

---
type: project
status: active
updated: 2026-12-27
summary: AJ's work app (repo ajthereal/hq, Google Sheet via Apps Script). New Daylight look live as an option since 24 Dec 2026; Stock and Health are their own apps in the same repo.
aliases: [HQ, AJ HQ, Namelist, Lists tab, HQ Today]
links: ["[[crm]]", "[[people-tree]]", "[[travel-itinerary-app]]", "[[worship-app]]", "[[success-together-team]]", "[[go-pro-philosophy]]", "[[quiz-leads]]"]
---
# HQ (personal work app)

> AJ's all-in-one work app: GitHub Pages web app (repo ajthereal/hq) + Google Sheet via Apps Script. Merged from 5 memory notes.

## Now
24 Dec 2026: new "Daylight" look is live beside the old one: tap "Try it" on Today, go back in Find > Settings. Three tabs: Today (next thing large, colour = hour, asks how a consult went, closes the day), Team (three closest calls, one circle per person), Find (one search over people, notes, products, tasks, lists). Stock (hq.alvacy.com/stock/) and Family Health (hq.alvacy.com/health/, details private) are their own apps in the same repo and use the same sheet connection. Next: his feedback after some days of use, then remove the old look. Design notes in the repo: DESIGN.md (Daylight) and README. The version before all this is branch archive/before-daylight.

Live at hq.alvacy.com on iPhone and iPad. Leaning from one super app toward small, polished separate apps; first test is [[studio]]. Master CRM and monitoring. Latest (29 Nov 2026): add "Upload PDF" button in Monitoring tab for the Team Genealogy PDF. Newest decisions win; superseded items are marked.

## Detail
## Architecture (current)
- HQ = the app in GitHub repo ajthereal/hq (public repo; never put team names/volumes in it). Earlier claude.ai "HQ" artifact was only the mockup; Success Together CRM artifact is the old CRM.
- No Supabase, no Cloudflare (dropped 31 Oct 2026). GitHub Pages plus a Google Sheet via Apps Script. Plain HTML/CSS/JS in one index.html, no build step; also apps-script.gs, sw.js, manifest.webmanifest, icons/, CLAUDE.md (rules), README.md. Small commits with plain messages.
- Data: Google Sheet "HQ Data" (id in AGENTS.md rule 7) with one tab per kind: tasks, people, habits, habitlog, content, trips, teamdata (plus wsongs/wsets for [[worship-app]], health tabs in private vault). Live file is the larger "HQ Data" in Drive (a second empty one exists, ignore). Apps Script web app is the only API: GET ?token&name=<tab>, POST {token,name,rows} overwrites a tab, plus events from his main Google calendar and adding meetings (default 2 hours).
- The Apps Script URL and secret token are not in the repo; typed once into HQ's "Hubungkan Google Sheet" screen and stored only on each device. Without the link HQ shows sample data. Device caches tasks, people, content, trips in localStorage.
- Claude reads and writes data via the Google Sheets connector, not the Apps Script URL (workspace can't reach script.google.com). Tab ids: people 777001, tasks 1958219726. people columns: id, name, stage, tags, market, phone, lastContact, lastOrder, nextDate, nextAction, hot, notes, verify, trmeStart, sponsor, birthday; dates as text yyyy-mm-dd.
- Blind spots computed in index.html: stages Prospect, Closing, Warming Partner, TRME Active, Partner with no nextDate count as "tanpa follow-up"; Customer or TRME Active whose last order is 25-120 days ago count as reorder window.
- Reminders in Today = task row with date (yyyy-mm-dd), t, part, ic, c, done. After WhatsApp chats, Claude matches names from screenshots and sets lastContact to that day; write path is the Apps Script people tab or a repo change, never a Claude artifact DB.
- Team volume: teamdata rows type tov, period yyyy-mm, scope org / personal / leg:<name>, comma-decimal text values, note "per <date>" on the org row. Method: personal = root GSV, each leg = level-1 member's LTSV, org = personal + sum of level-1 LTSV. HQ reads types tov and cfg. Meeting attendance (RCP/MSM/BSE I) goes in as type mtg rows (scope rcp/msm/bse1, period yyyy-mm-dd, note = JSON list of names), feeding the Meetings tab.
- Phone numbers: never reject short numbers (some are 20 years old); an 8-digit number for someone in Singapore gets +65. Contacts .vcf was matched to fill missing phones (22 Nov 2026).

## Product history and decisions
- Oct 2026 (superseded by the simple plan): all-in-one personal app uniting PT AHU accounting, CRM, ST Monitoring, Trip Board, Nu Skin VNG page, WhatsApp actions, IG/Threads, YouTube planning, calendar, Bible reading; planned on Supabase + Cloudflare; Tiimo-style design ("I love it", 31 Oct); Today must never hide a task (Tiimo pain point). HQ is for him only, forever. Built by Claude Code on Sonnet, never Opus.
- 31 Oct 2026: found full setup too complex; "Go ahead" to GitHub Pages + Google Sheet; fresh main branch, old rules wiped.
- HQ includes a Trips tab; the separate Trip Board artifact is retired ([[travel-itinerary-app]]). Theme choice (Auto/Light/Dark) hidden in settings.
- 1 Nov 2026 Namelist decisions: every item in Today gets a type-specific checkmark; ticking a person sets lastContact to today, sets next follow-up by stage and logs one history line. Namelist lists: OPP (expected product TRME, Duo, RESET, other), Convention and Meeting (invited/confirmed/came). Per-list checkmark = "done what I wanted in this list"; ticking in a list records contact; un-ticking only undoes. Archiving keeps the person's own follow-up. One person can be on many lists but stays one record.
- HQ people tab is the single master database (birthday, email, WhatsApp, purchases by date/product for reorders and promo finder). Merge/recheck of people data only when he asks.
- 4 Nov 2026: daily habit of connecting with at least 3 people; Today's Top 3 fixed for the day, rotates next day. Habits listed as Morning, Noon, Evening.
- 8 Nov 2026: People stages Namelist, Relationship, Prospect, Closing, TRME Active, Customer, Warming Partner, Partner, Not Now (plain names kept). Warming Partner = next step an ABC & Leverage meeting; Partner = already on Team tab. Closing for a Customer = 90-day TRME onboarding; for a possible Partner = their "yes" (path BR -> 10K -> Ruby; tracking parked).
- 10-11 Nov 2026: goal consistency in Revenue Generating Activities; most-skipped: posting content and adding new names; "fresh start" button for overdue pile. Layout: Today = one Morning/Noon/Evening schedule (habits, calendar, tasks), then Overdue, No date, Tomorrow, "Anything missed?"; Work tab (this month's numbers, Top 5 people, Follow up, Reorder, Blind spots); on iPad tapping a person opens the right pane. People tab focuses on his own "group" (customers and prospects contributing to personal GV); BRs join Team. "Waiting" section for messaged-but-no-reply.
- 12 Nov 2026: Library tab for ebooks (Drive folder "eBooks"; "scan my books" = add new files); reader close to Apple Books, no landscape.
- 20 Nov 2026: approved full "calm & soft" redesign (Tiimo pastels, day rail); tabs Today, People, Team, Library, More; old Work, My Group, Lists live inside People as Focus / My group / Lists (supersedes "never change the look", 1 Nov). Telegram chosen as notification channel: morning plan ~06:45, midday ~13:00, evening wrap ~20:30, quiet when on track.
- 20 Nov 2026: wants a daily journal (who I met, what I did, what I think, closing / no closing) via an artifact plus skill (hq-journal), since entering items in HQ is hard.
- 22 Nov 2026: WhatsApp buttons pre-fill one of two alternating Indonesian greetings ("Yooohooo~! [nickname] apa kabarnyaa?!?" / "Haaai~!! [nickname] apa kabarnya kamuu??"); supersedes 11 Nov "empty chat" rule. Instagram message option added for IG-only contacts; nickname entered only on iPad/desktop. Team tab renamed "Monitoring" (now means the HQ tab).
- 29 Nov 2026: "Upload PDF" button in Monitoring tab; Apps Script writes teamdata rows (replaces Duet/Claude daily update).
- Family Health tab exists (data in private vault).
- 13 Dec: the Content tab (Notion Pipeline kanban) feels like it failed.
- 24 Dec: approved Daylight and building it, Stock and Health as separate apps, and checkup reminders for the whole family. One personal goal everywhere (largest pdl target of the month, else 10,000). People who never replied come back after 14 days, five at a time. Merged people are left out of counts and search.
- 24 Dec: RCP attendance is a page with the whole team that he ticks one by one, with a message button per person, not a short list picked by HQ ("more caring"). Sheet tabs classpeople and classlog; old lists in teamdata (mtg rows) still count. Grouped by team (who is under who), because he looks people up by team; filter All, Joined, Not joined so he can invite those who came to the postmeeting. Couples are two people there, each ticked on their own (24 Dec); until that day their history is shared. Ayu (under Lucky Melita) is not Ayu Dian. William and Lelie in old lists are William Kristiady and Lelieyanti. Tien's husband William never joins RCP, so he is hidden there. Cipto Ho and Mathias Aryesam are under Jeffrey Nova, Bambang under Bonny, Catarina Hanung under Damai Cathy, Tezha under Tien.
- 14 Dec: reconsidering HQ as a super app. HQ moved to its own address hq.alvacy.com (GitHub Pages custom domain, CNAME at Namecheap; the old github.io link forwards).

## Superseded
- Success Together CRM artifact, old Monitoring dashboard artifact, Trip Board artifact, Tiimo, Cloudflare/Supabase plan, empty-chat WhatsApp rule.
- 30 Nov–1 Dec: Blind spots renamed "Relationship Reconnect" (plus "Need to know") in People > Focus; quick-add task field on Today; Telegram meeting brief 15 min before meetings and text-to-task via bot. AJ finds Today's "Needs you" redundant (limited to 3 people); follow-ups live only in Relationship Reconnect. Not-actionable people get Next action starting with "Waiting".
- 1 Dec: Monitoring tab redone (BR goals and GSV, TOV pace, Rising list as teamdata type rising, non-BR alignment names as type gnode, monthly goals in the mon tree row, month switcher). Red/green sync dot on every Menu button; sync gets 20 s with retries before any error notice. 5 Dec: hard personal GSV deadlines as teamdata type pdl (3K by 7 Dec, 10K by 14 Dec), shown in Monitoring and as a nudge, not as phone reminders.
- 1 Dec: Content tab syncs automatically with the Notion Pipeline database (Apps Script to Notion, no Claude), with a kanban to control Status. Library: Listen uses the iOS Spoken Content voice (no picker in HQ; plain read-aloud, silent-mode fixes dropped 4 Dec); "Sync books" button scans the Drive eBooks folder (new books go on shelf New; needs library-sync file and syncbooks line in doPost).
- 1 Dec: people memory: hidden "encounters" tab in HQ Data (id, date, pid, name, place, city, looks, talked, via, tags, raw), for Claude only, logged by chatting in the pinned Claude Project "Log" on Sonnet. HQ Namelists cleaned to three: this month's new-people list, buyers of the last 3 months, past customers to reorder. December challenge: 5 new names a day (155).
- 2 Dec: genealogy PDFs are renamed yyyymmddhhmm, one snapshot per day (last upload) is enough; his own LTSV is not printed so it is counted from everyone under him. Purchase logging in HQ is dropped in favour of free-text orders analysed by Claude on request. AJHQ Apps Script has over 50 Script properties, so new ones must be set by a small PropertiesService function.
- 3–4 Dec: code split out of index.html; five Impeccable fix packs approved and pushed; push notifications through a small function in the ST app's Supabase project (exception to no-Supabase), one notification at a time, no quiet hours.
- 6 Dec: pushes arriving in a burst were bad. Only new quiz/Threads leads (live), meeting briefs, failures and "Genealogy PDF is old" buzz; everything else goes quietly into a new Chat tab (notification history) that replaces Telegram for outbound messages. Also wants a Leads tab in HQ to work his own quiz leads, built on HQ people rows (see [[quiz-leads]]).
- 9 Dec: HQ People gets a shortcut button that opens the Log Claude project (chosen over a built-in chat on the paid API). Log instructions stay short; Claude asks once for a missing key detail. He also journals there and expects people, to-dos and journal entries to be filed without explaining.
- When adding or updating people (e.g. from Instagram screenshots), always fill the ig column, especially without a phone number, so Message opens their Instagram DM.
- 14 Dec: asked to remove HQ's Library and Content tabs now that the standalone Library ([[library]]) and [[studio]] apps work, so HQ carries less.
- 17 Dec: wants HQ fixed as a proper CRM that feeds his Claude iPhone widget: a daily counter of new people met and how many moved through the funnel, a status per person including rejected. Plan approved and pushed: date added per person, append-only stagelog tab, "Said no" = Not Now with a reason, separate widget key.
- 18 Dec: HQ People is his relationship manager for everyone; a standalone CRM app connected to People is planned, see [[crm]].
- 26 Dec 2026: doesn't use HQ's journal feature (nightly journal draft on Close the day); scrapped.
- 27 Dec 2026: wants the daily Nu Skin V&G volume pull done by a script that just runs (he authenticates), not Claude clicking around. Plan: Python on GitHub Actions in private repo ajthereal/nuskin-pull, login kept as secrets he enters himself. Also pulls the GPS score card, member ARO/title changes, building block progress and syncs his V&G Group (customers and purchase accounts). He pasted the vg-sync Apps Script himself; runs every 2 hours 8 AM to midnight WIB, one HQ push per run only when volumes changed.
- 27 Dec 2026: HQ People is the central people database shared by HQ, [[crm]] (Closer) and the Transform app. Fix in place, not a rebuild: link each person's official V&G Group name to the People name, clean double entries, customer sync adds phone, address and birthday for VIP customers. Same-phone matches wait for his tap the first time; link/merge review screens live in HQ People (not Closer).
- 27 Dec 2026: "(LT)" after a leg's name in genealogy PDFs means the line has enough volume to become Leadership Team; legs are saved under the plain name and LT is a separate flag shown as a badge in Monitoring.
- 27 Dec 2026: all Log data goes into HQ Data (people, encounters, touchlog, tasks); see [[log-project]].

## Log
- 2026-12-27 — 26-27 Dec: journal scrapped, nuskin-pull V&G sync, People as central database, LT flag
- 2026-12-20 — weekly memory sync: Library/Content tabs to be removed, CRM funnel plan
- 2026-12-14 — weekly memory sync: now at hq.alvacy.com (was ajthereal.github.io/hq); smaller separate apps, Studio replaces the Content tab
- 2026-12-13 — weekly memory sync: Log shortcut button, ig column rule
- 2026-12-06 — weekly memory sync: HQ decisions 30 Nov–6 Dec (Reconnect, Monitoring, Chat tab, notifications, people memory)
- 2026-11-29 — Added Upload Genealogy PDF (parsed on device, checked, saves Monitoring + Genealogy), Today journal card (OK/Edit), Brain note to inbox tab, and automations.gs (free scripts replacing Duet routines, Telegram messages). Duet paused; thinking routines now Claude scheduled tasks on Sonnet.
- 2026-11-29 — Upload PDF button decided; hq-architecture updated.
- 2026-11-22 — WhatsApp greetings, IG option, Monitoring rename, Genealogy tab.
- 2026-11-20 — Calm & soft redesign; Telegram notifications.
- 2026-11-12 — Library tab.
- 2026-11-01 — Namelist and master people decisions.
- 2026-10-31 — Simplified to GitHub Pages + Sheet.
- 2026-10-30 — Original plan.

## Audit 2026-12-03 (read-only code review)

Checked: `node --check` on all 28 js files and sw.js passes; a headless Chromium load of index.html at 390px and a click through the main tabs gave zero page errors; a scan of every called function against the loaded scripts found nothing undefined; script order in index.html matches SHELL in sw.js; every frontend action (pushsub, pushtest, syncbooks, event, teamupdate, teamfocus, journalupdate, inboxadd, stockadd) and GET name (_info, _rec, _waudio, _file, stocklog, events) has a handler in apps-script.gs doPost/doGet. Not tested on a real iPhone or against the live Apps Script.

### Critical (breaks or loses data)
- None verified. The empty-write guard (apps-script.gs:~121 `empty-refused`) and the device-side PEND/DIRTY queue (js/sync.js:7) protect against data loss.

### Should fix
- sw.js:2 — install precache uses `c.add(u).catch(()=>{})`, which reads the browser HTTP cache (GitHub Pages caches ~10 min), so a new `V` can store old files, and failed files are skipped silently. Fix: `c.add(new Request(u,{cache:'reload'}))`, and log or retry failures.
- css/app.css:131 and css/app.css:189 — `100vh` is taller than the visible area in iOS Safari, so the pager and timeline overflow under the toolbar. Fix: use `100dvh` (already used at lines 97 and 212).

### Quick wins
- js/boot.js:6, js/content.js:49, js/library.js:119, 121, 143, 596 — empty `.catch(function(){})` hides failures against the "say why" rule. Fix: show a short toast (service worker, content refresh, library covers and file list).
- README.md:41 — names the Supabase project. Fix: say "the HQ push project" instead.

### Security / public-repo exposure
- No tokens, VAPID private key or push secret in the repo; TOKEN, HQP_URL, HQP_SECRET and NOTION_TOKEN are placeholders (apps-script.gs:5, notify.gs:12-13, notion-sync.gs:6). Git history is a single commit, with no earlier secret.
- apps-script.gs:175-177, 379 and 378 — real Drive folder IDs (ebooks, meeting recordings, worship audio, stock) and the stock Sheet ID. Fix: move to Script Properties and keep sharing private.
- automations.gs:33 (quiz Leads Sheet ID) and notion-sync.gs:7 (Notion database ID). Fix: move to Script Properties.
- supabase/hq-push/index.ts:10 — SHA-256 of the push secret is public. Safe only because the secret is a random VAPID key; do not ever reuse a guessable secret. automations.gs:207-208 lists the bank statement sender addresses (shows which banks AJ uses).
- No personal team names or volumes found in js, gs, html or md files (js/sample.js uses generated names).

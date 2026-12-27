---
type: spec
status: active
updated: 2026-12-27
summary: Product spec for the #transformwithST client-coach app (live at alvacy.com/app, Milestones 1 and 2 done), replacing Nu Skin's ageLOC® TRME® SEA app.
aliases: [Transform app, TRME client app, ST client app, coach app, alvacy.com/app]
links: [alvacy-website, hq, quiz-leads, success-together-team, product-knowledge, future-ideas]
---
# #transformwithST client-coach app (spec)

> Replaces Nu Skin's weak ageLOC® TRME® SEA app (hard to monitor customers, no client-coach communication). For AJ's team and his Success Together sidelines.
> M1 is live at alvacy.com/app (repo ajthereal/alvacy, folder /app, Supabase free project "transformwithst", Singapore). M2 is approved.
> Free tier only: no Supabase Pro (US$25/mo). All UI text in English. Product name always "ageLOC® TRME®".

## Now
- 27 Dec 2026, version 5 LIVE (main fd52689): fast opening. The last screen shows at once from a copy on the phone (js/saved.js, IndexedDB, 7 days, wiped on sign out), then refreshes; photos load after. Saved data is only for read screens (SAVED in app.js), never for forms. App files, fonts and supabase-js (app/vendor) are kept on the phone by sw.js. Simulated coach opening 4.2 s to 0.4 s; not yet confirmed on a real iPhone.
- Since version 5 phones keep files by ?v=N: ANY change under app/ must go out with scripts/app_release.py or phones will not get it. A new js file needs a modulepreload link in index.html (the script stops if it is missing).
- 26 Dec 2026, version 4 LIVE (main 30a63d9): in the Me tab a coach can record a full check of their own, all optional: 7 Omron numbers (typed or read from 7 photos), 7 tape measures, 4 body photos, plus Prysm. Routes /me/check, /me/check/<id>, /me/compare; the flow is shared with client reviews (js/review.js, dr.own). Entries on the same day merge into one reading. Body photos stay private even when numbers are shared. No database change. Tested on mock data only; a real Omron reading and photo save on a coach's own record still need one try on a phone.
- 24 Dec 2026, version 3 LIVE (main 9c55920, function remind deployed): lifestyle plan has one switch per product (LifePak, RESET, Y-Span, R2, Marine Omega, TrimShake for dinner), for the coach's own Me tab and for each customer in Setup. Plan flags life_* in clients.plan. LifePak and Y-Span are twice a day (label and 90-day book). A customer can be on lifestyle from day one (Add client) or be switched any time (Setup, Plan). TrimShake reminder at 17:00 also for lifestyle people with it on.
- 24 Dec 2026: the redesign AJ approved ("Build", then "Go") is LIVE at alvacy.com/app as version 2 (main 905cdd2). Database migration coach_tracking_and_privacy applied; functions account, remind, notify, ai deployed from app/functions; AJ's face is set as his profile photo. Checked after launch: every live file matches the tested build, all four reminders scheduled, customer data untouched.
- Releasing a new version: python3 scripts/app_release.py (stamps ?v=N and version.json), commit, push main. Open apps update themselves once nothing is unsaved. An app installed before version 2 may need to be closed fully and opened again once.
- Not tested on a real iPhone yet: camera, a real 7-photo Omron reading, notifications, face photo upload, a new customer and a new coach signing up on version 2. AJ should do one real run before inviting the team.
- Each coach gets a "Me" tab for their own food and numbers: private, optional sharing of meals and numbers (never body photos) with the team leader. Teams for other leaders are separate and see nothing of each other.
- M1 live: email+password login, clients, reviews, posts (weigh-ins and food diary), comments and reactions, daily checklist, photos, helpers, push subscriptions. Home-screen name "Transform", serif "t." icon, header shows #transformwithST in small serif.
- UI direction is fixed ("Direction B", Town-app inspired). Only polish from here, no redesign.
- Next: M2 (below). HQ push notifications will also go through a small function in this same Supabase project.
- Open questions for AJ are at the bottom.

## Detail
### Latest decisions
- 8 Dec: every client gets daily push reminders: breakfast in the morning, lunch, and TrimShake at 5pm.
- 13 Dec: next phase (status check, finish M2, stress test, polish) handed to Duet in its own channel "st-apps", to use Duet's free weekly promo credit (until 8 Jan 2027).


### 1. Roles and permissions
| Role | Can do | Cannot do |
|---|---|---|
| Client | Own profile, daily checklist, post weigh-ins and meal photos, upload own review photos and self-measurements (remote), comment and react on own feed, see own charts | See other clients; edit coach-entered review numbers |
| Coach | Everything for own clients: create client, set product toggles, enter review numbers, upload photos, comment and react, schedule extra reviews, close day 90 | See other coaches' clients (unless added as helper) |
| Helper (upline) | Per client, a coach can add an upline as helper: same rights as the coach on that one client (flexible, low complexity) | Manage the client's owner or delete the client |
| Admin (AJ) | All clients in the team, manage coaches, team settings | n/a |

Rule: sidelines must not see each other's business ([[zoom-room]] rule applies). Enforced by Row Level Security: a row is visible only if the user is the client, the owning coach, a helper on that client, or admin of the team.

### 2. Client journey (day 0 to 90 to lifestyle)
1. Day 0, Kickstart session: coach creates the client, sets product toggles, takes first review (Omron photo, tape, 4 body photos, Prysm if available). No calorie counting.
2. Daily: checklist driven by the client's product toggles; weigh-in and meal posts; coach comments and emoji/sticker reactions (replaces per-client WhatsApp groups).
3. Day 7: compulsory review.
4. Then a review every 2 to 3 weeks (minimum 3 to 4 reviews over 90 days). Coach may add extra reviews before the close.
5. Day 90: close review, before/after share card, Nu Skin 90-day challenge pack submission.
6. Day-90 lifestyle step: onboard to lifestyle supplements (minimum LifePak + Marine Omega on repeat), checklist switches to lifestyle mode.
7. Steps only later via Apple Health in a real iPhone app. Client-typed steps were rejected.

Review content (each review):
- Omron photo with the client's face in frame, 7 readings: weight, body fat, visceral fat, BMI, BMR, body age, skeletal muscle. Auto-read by AI in M2; until then the coach types them.
- Tape: waist at navel, waist +5 cm, -5 cm, -10 cm; thigh 15 cm above knee; calf 10 cm below knee; arm 12 cm above elbow.
- 4 body photos (front, back, left, right) in 4:5 portrait, plus a Sharia version for the Nu Skin challenge submission.
- Prysm scan when the coach has one.
- Remote clients self-measure with in-app guides (including thigh, calf, arm); coaches enter the numbers themselves.

### 3. Screens
Client side:
- Home (today's checklist, next review date, day counter)
- Feed (own weigh-ins and meals with coach comments and reactions)
- Post (weigh-in, meal photo)
- Progress (charts, toggle between weight, body fat, muscle, visceral fat, body age, tape)
- Reviews list and review detail, before/after compare
- Measurement guides (tape and photo how-to)
- Product plan (what I take)
- Profile and notifications settings
Coach side:
- Client list with status chips (overdue review, no post in 24h, day count)
- Client detail (feed, reviews, plan, helpers, notes)
- Review entry (Omron photo, 7 readings, tape, photos, Prysm, notes)
- Plan editor (product toggles)
- Add client / invite
- Activity inbox (new posts to react to)
- Helpers management
- Admin: coaches and team

### 4. Data model (Supabase, matches built tables)
- teams(id, name)
- profiles(id = auth uid, team_id, role [client|coach|admin], display_name, created_at)
- clients(id, user_id, team_id, coach_id, full_name, start_date, status [active|closed|lifestyle], goal, plan jsonb [product toggles], ...)
- client_helpers(client_id, coach_id) unique pair
- reviews(id, client_id, review_date, kind [kickstart|day7|regular|extra|day90], weight, body_fat, visceral_fat, bmi, bmr, body_age, skeletal_muscle, tape jsonb [waist, waist_plus5, waist_minus5, waist_minus10, thigh, calf, arm], prysm, notes, created_by, created_at)
- photos(id, client_id, review_id nullable, kind [front|back|left|right|sharia_*|omron|prysm|meal|weighin], path, created_at)
- posts(id, client_id, type [weighin|meal], body, photo path, created_at)
- comments(id, client_id, post_id, author_id, body, created_at)
- reactions(id, client_id, post_id, author_id, emoji, created_at)
- checklist(client_id, day, item, done) unique (client_id, day, item)
- push_subscriptions(endpoint, keys, user_id)
- app_secrets (server only, holds keys; never exposed to clients)
M2 additions (proposed): ai_readings(id, photo_id, model, raw jsonb, confirmed bool), challenge_packs(client_id, status, submitted_at), notifications(id, user_id, kind, payload, sent_at), lifestyle_plan(client_id, items jsonb, started_at).
Edge functions in repo: functions/ai (Gemini) and functions/notify (push).

### 5. Photo storage plan (free tier)
Free tier limits: about 1 GB file storage, 500 MB database, 5 GB egress per month. Photos live in the private Storage bucket "photos", paths start with the client_id, viewed via 1-hour signed URLs. Client-side compression before upload (already built):
- Review and body photos: longest side 1280 px, JPEG quality 0.75, 4:5 crop, about 150 KB each.
- Omron and Prysm photos: 1280 px, quality 0.75, about 200 KB (must stay legible for AI).
- Meal photos: 900 px, quality 0.7, about 80 KB.
Math per client over 90 days (assuming 2 meal photos a day, 5 reviews):
- Reviews: 5 x (4 body + 4 Sharia + 1 Omron + 1 Prysm) is about 5 x 1.55 MB = 7.8 MB.
- Meals: 180 x 80 KB = 14.4 MB.
- Weigh-in posts and misc: about 2 MB.
- Total about 25 MB per client, so about 40 clients per 1 GB.
Sharia photos are a second set the client shoots (AJ, 3 Dec 2026), so they are stored and counted above. Savings levers, in order: (1) Sharia set kept at 1080 px, quality 0.7; (2) recompress meal photos to 640 px at 50 KB after day 90 (saves about 5 MB); (3) delete meal photos older than 60 days after close, keep review photos forever; (4) cap Prysm and extra photos. With 1 to 3 applied, about 18 to 20 MB per client, about 50 clients on free tier. Monitor usage in-app for admin; warn at 70 percent and tell AJ plainly, never fail silently. If the limit is ever near, move old review photos to Cloudflare R2 or Google Drive (free) rather than Supabase Pro.

### 6. Milestones
- M1 (done, live): login, clients, reviews, feed, comments and reactions, checklist, charts, photos, helpers, push subscription plumbing.
- M2 (done, live 13 Dec 2026; Omron read is one photo per screen, photo set labelled "Modest"):
  - AI Omron photo reading (Gemini via functions/ai): read 7 values, show them for the coach to confirm, store raw output. Face must be in frame.
  - AI plate check on meals (no calorie counting, only plate quality feedback).
  - Notifications: review due, new coach comment, missed days, via functions/notify; also HQ push through the same function.
  - Nu Skin 90-day challenge pack: the coach enters it into Nu Skin's web Google Form (AJ, 3 Dec 2026). The app shows a copy-ready pack: each number with a Copy button in the form's field order, Sharia photos downloadable for upload, and a 'Submitted' tick with date.
  - Day-90 lifestyle step: LifePak + Marine Omega minimum, repeat reminders.
  - Before/after share card (shareable image with #transformwithST as main branding).
- M3 (proposed):
  - Real iPhone app with Apple Health (steps, weight sync), push on iOS.
  - Team leaderboard (opt-in, privacy-safe).
  - ST Kit: onboarding materials and scripts for coaches inside the app (see [[success-together-system]]).
  - Reorder reminders linked to [[product-knowledge]] cycles; link to HQ people.
- M4 (ideas): coach analytics (which clients are slipping), multilingual later if ever needed, Prysm scan import.

## Open questions for AJ
1. (Answered 3 Dec: Sharia photos are a second set the client shoots.)
2. (Answered 3 Dec: submission is by entering into Nu Skin's web Google Form.) Follow-up: send the form link or screenshots of its fields so the pack can match its order.
3. Free-tier ceiling: at about 40 to 70 clients, where should old photos go (R2, Drive) and who is the cut-off for deleting meal photos after day 90?
4. Should clients be allowed to see coach-only notes or Prysm results?
5. Who can close day 90 and trigger the lifestyle step: coach only, or helper too?
6. Push on iPhone web app needs install to home screen; is that acceptable until the real app in M3?
7. Should the leaderboard in M3 show real names or only first names and initials?

## Log
- 2026-12-24 — Redesign live as version 2 (Claude Opus): database, four server functions, app files, all checked on the live site.
- 2026-12-24 — Redesign built (three Sonnet builders, two fresh-eyes reviews), on branch redesign, waiting for the database step.
- 2026-12-24 — Audit (Claude Opus, two fresh-eyes Sonnet reviewers). Fixed and live: account-link columns on clients locked to the server, coaches no longer read other coaches' client names, password rule is 8 characters on every screen, weigh-in saves from one screen, unanswered meals stay in Needs you for 14 days (was 3), missing kickstart shows in Needs you, lists page past 1000 rows. SQL kept in app/sql/2026-12-24-lock-client-account-link.sql. Still open, planned for the redesign: coaches cannot see daily ticks, no delete or edit for meals and numbers, no range check (720 kg saves), planned reviews cannot be moved, no forgot-password help, clients who never joined are not flagged, Reply opens the client page instead of the meal, "Ibu" is taken as the first name, 7 Omron photos must be added one by one, app updates can wait until the app is fully closed.
- 2026-12-13 — weekly memory sync: daily reminders wish and Duet handover
- 2026-12-13 — M2 finished: challenge pack Copy buttons (order is a guess until AJ sends the form fields), Submitted tick, Modest photo ZIP, review-due and missed-days push at 08:00 (remind slot daily), reminder texts without emoji, account function source in repo. Photos shrunk (meals 640 px q0.6, body 1080 px q0.7, Omron 960 px q0.7). Stress test (20 coaches, 150 clients, 90 days, test data deleted): database 12 to 53 MB, fine; leader feed queries 0.7 to 1.4 s each because read policies check each row; photo storage about 28 MB per client after shrinking, so the free 1 GB holds about 35 clients at a time. Fast read policies and foreign-key indexes need AJ's yes (Claude Opus).
- 2026-12-03 — AJ answered: Sharia = second photo set; challenge submitted via Nu Skin's web Google Form. Storage math and M2 pack updated (Claude Opus).
- 2026-12-03 — Spec created from AJ's stated decisions and a read-only skim of ajthereal/alvacy /app (Claude Sonnet 5.5).

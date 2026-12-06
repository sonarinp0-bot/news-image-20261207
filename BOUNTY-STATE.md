# BOUNTY-STATE — news-image-20261207

## Competition (verified via make.fun API, 2026-12-07 00:30 WIB)
- Slug: `u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202`
- Title: "Today's News in One Image: sum up Monday 7 December 2026 in a single page"
- URL: https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202
- Prize: $4 total, 10 places paid (1st $1.20, 2nd $0.80, 3rd $0.55, 4th $0.40,
  5th $0.30, 6th $0.25, 7th–8th $0.15, 9th–10th $0.10). Entry fee $0.
- Published: 2026-12-06T16:16:18Z. Deadline: 2026-12-07T16:15:00Z / 23:15 WIB.
- Submissions at check (2026-12-06 17:30 UTC): 317. Sponsor: nenkmaulana98-ops.
- Deliverable: program writes ONE image to /output/entry.png; PNG or JPEG,
  at most 1 MiB, at most 1024x1024. AI judge compares images pairwise, win rate.
- Repo: public GitHub repo owned by entrant, created after the competition
  opens, OSI-approved license, program at main.ts (Node 22) or main.py in root.
- Transcripts required. At most 5 submissions per UTC day; last one is final.

## Entry
- Repo: https://github.com/sonarinp0-bot/news-image-20261207 (to be created)
- Program: `main.ts` (Node 22 stdlib only) copies `entry.png` to the output
  dir after a PNG-header gate check; byte-identical copy, deterministic.
- Image: `entry.png`, 1024x1024 PNG, drawn by `render.py` (Pillow, fixed
  fonts/layout, no randomness, no network). Design: "THE WORLD IN ONE PAGE —
  Monday 7 December 2026", 6 stories:
  1. Israel lead — Eisenkot midnight deadline + Hamas chief killed (AP)
  2. Australia — 15,000 at Bondi remembrance; man arrested (AFP/BBC)
  3. Sri Lanka — 120 arrested in scam raid (AFP)
  4. The Gambia — Barrow wins third term 39.3% vs 34.5% (Reuters)
  5. Britain/Ukraine — MI6 chief: 600,000+ Russians killed; AI warning (CNN)
  6. Sport + week ahead — Verstappen wins Abu Dhabi GP (Formula 1);
     Fed meets; US funding ends Fri 11 Dec (AP/Medium)
- Each card carries its reporting date; sources in SOURCES.md. No invented
  quotes. Disputed items (Hormuz tanker claims, F-16 loss) left out.

## Validation evidence
- Two-run determinism: PASS — main.ts run twice to /tmp/out1 and /tmp/out2;
  sha256 53fff4b65685b08a3cf4f75dec996efe0ad1c4aaea0e4e1ad8c6211a4a6c194a
  identical to repo entry.png (2026-12-07 00:38 WIB).
- Size/dimensions: PASS — 1024x1024 PNG, 165,124 bytes ≤ 1 MiB.
- Image read back 2026-12-07 00:35 WIB: clean, no overlapping/clipped text;
  one fix applied (Hamas line added to the lead visual panel), re-rendered
  and re-checked at 00:37 WIB.
- Kit check 2026-12-07 00:40 WIB (check-output.json in work dir, commit
  ab783ae): competition_open PASS, snapshot PASS (9 files, 191,707 bytes),
  license_osi PASS (MIT), entrypoint PASS (main.ts, node22). Overall
  ok: false ONLY because transcripts_present fails — no bundle uploaded
  yet; the parent bundles at submit time.
- Bundle dry-run: 2 sessions found (this build session + parent session);
  expected "0 usage rows" warning — parent attaches usage rows at submit.
- Secrets grep: clean (no API key / private key / token / email in repo).
- Repo: public, created 2026-12-06T17:34:18Z (after opening 16:16:18Z),
  About set (description, homepage, topics makefun/ai-agents/bounties/growth).

## Risks
- 317+ submissions already in; field will grow. 10 paid places, top prize
  $1.20 — small bounty, consistent with the operator's small-bounty strategy.
- Most stories are from the 7 Dec news cycle but were reported 5–6 Dec;
  each card is dated honestly. The judge weights "dated Monday 7 Dec"
  stories; the lead (Eisenkot outcome) is genuinely Monday's news.
- Name spelling: AP writes the Hamas chief "Nafiz Sobaih"; the image uses
  "Nafez Sabih" as yesterday's entry did from Horizon — same person.

## Status
- Built, validated locally. NOT submitted — parent submits from the top level.

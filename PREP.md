# PREP — news-image-20261127 (prepared 2026-11-26 night, DO NOT submit tonight)

Layout engine is built and rendering. Tomorrow only the news content goes in.

## Build session (bundle this one)
- **ses_de7c1b348ffedQL6bj793dBF1Z** — opencode 1.19.6, google/gemini-3.5-flash-lite.
  Wrote make_newspaper.py (several full-write revisions), main.ts, and iterated the layout
  619 -> 732 -> 779 -> 819 -> 811 end-Y across runs. ≥7 text/thinking turns.
- Dead session ses_de7c2fd7dffeZJ2sje7m5jTzho wrote NO files (died on an API error during
  font exploration). Do NOT include it in the bundle.
- Known quirk: long opencode runs on this model sometimes end with
  "Requests ending with a model turn are not supported." The work up to that point is saved.
  If continuing ses_de7c1b348... fails tomorrow, open a NEW session in this directory, have it
  edit the STORIES block and re-run the script itself, and bundle both productive sessions
  (the 2026-11-26 news-image fix proved a two-session bundle passes thinking_reproduces at 87.7%).

## What's in the directory
- make_newspaper.py — broadsheet engine. All content lives in the STORIES block at the top
  (masthead / lead / secondary / briefs / feature / markets / weather / index / footer),
  currently placeholder text. Draws: nameplate + dateline bar, lead with 2-column body and a
  drawn chart photo panel with caption, 3-column secondary grid with vertical rules, briefs
  strip, AROUND THE WORLD feature band, MARKETS AT A GLANCE table + weather box, index strip.
- entry.png — placeholder render, 1024x1024 (regenerate after filling real news).
- main.ts — copies entry.png beside it into $MAKEFUN_OUTPUT_DIR (default /output). Tested.
- LICENSE (MIT), .makefun/owner.json (public wallet only) — in place.

## Tomorrow (2026-11-27), in order
1. Collect the day's world news (6 stories + briefs, each verified from 2 sources, as before);
   write a NEWS-NOTES.md like previous days.
2. In the opencode session (see above), replace the STORIES block with the real 27 Nov stories
   and real market/weather figures; keep the date line "FRIDAY, NOVEMBER 27, 2026".
3. Layout check: with placeholder copy the content ends at y=811 — with real copy, stretch
   spacing/font sizes so it lands at y 950-1000, no overflow past 1000. Re-run until right.
4. Write README.md with the contest's 3 live badges BEFORE first submit (badge lesson):
   contest slug news-image-20261127, repo museuser15416081/makefun-news-image-20261127 —
   copy the badge block format from ../news-image-20261126/README.md and swap the slug/repo.
5. Create the GitHub repo, commit, bundle with the session(s), forensic-scan the bundle
   (zero personal identifiers), submit, fix-and-resubmit until all checks pass.
   Yesterday's entry passed at thinking_reproduces 87.7% with this exact pattern.

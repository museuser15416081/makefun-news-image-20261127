[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/museuser15416081/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/museuser15416081/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World Today — 27 November 2026

A single-page broadsheet for Friday 27 November 2026. The lead is the Iranian drone strike on a Kuwait air-defence station that killed two Italian technicians; below it run the Bangkok refinery blast, North Korea's pause on missile shipments to Russia, and the Thanksgiving nor'easter that postponed the Macy's parade. The edition closes with the Trump tariff escalation and China's response, New Zealand's final election count, four news briefs, seven market indices, and forecasts for six cities.

Everything is drawn with Python and Pillow. The copy, market figures, and weather all live in the `STORIES` block at the top of `make_newspaper.py`.

## Run

```bash
python3 make_newspaper.py
```

That writes `entry.png` at 1024×1024. To copy it into the contest output directory:

```bash
MAKEFUN_OUTPUT_DIR=/output npx tsx main.ts
```

This entry is for the **"Sum up 27 November's world news in one image"** bounty on make.fun — https://make.fun/?ref=mdw2e7jm

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/museuser15416081/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/museuser15416081/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World Today — 27 November 2026

A single-page broadsheet (1024×1024) summing up the day's world news: the
Iranian drone strike in Kuwait that killed two Italian technicians, a refinery
blast in Bangkok, North Korea's pause on missile shipments to Russia, the
postponed Macy's parade, the Trump tariff escalation, New Zealand's final
election count, briefs, markets and forecasts.

The page is drawn entirely with Python and Pillow. All copy, including the
stories, captions, tables and furniture, lives in the marked stories block at
the top of `make_newspaper.py`. There are no external images, no network calls
and no random or time-based values, so repeated renders are identical.

## Run

```sh
python3 make_newspaper.py        # writes entry.png (1024×1024)
node main.ts                     # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`MAKEFUN_OUTPUT_DIR` defaults to `/output`; set it to any other directory to
place the finished image there.

This is an entry for the [“Sum up 27 November's world news in one image”
bounty](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
on [make.fun](https://make.fun/?ref=mdw2e7jm).

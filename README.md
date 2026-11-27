# The World in One Day — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/danigbest/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/danigbest/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## What this is

A one-page news digest that sums up the world on Thursday, 26 November
2026 in a single 1024×1024 image. One day, forty stories, one poster.

The front page leads with the Gulf on fire — the Kuwait drone strike, the
Hormuz mine claims, the Houthi hit on the Aramco refinery, and Brent crude
past $91 — then three featured stories (Russia's strikes on Kharkiv and
Kyiv, the Thanksgiving storm that blacked out the US East Coast and
postponed Macy's parade, and the Dow erasing a 1,100-point plunge),
followed by a 33-item grid covering the rest of the day: Europe, Gaza,
energy accidents, courts, tariffs, and tech.

Every item carries a certainty dot: green means confirmed by major
outlets, gold means reported by one or two sources, red means rumoured or
denied. The legend sits in the footer.

## How it was made

The poster is drawn from scratch with Pillow — no photos, no templates.
`render.py` lays out the masthead, the lead panel with a stylised Gulf
scene (tankers, fire bursts, mines, waves), the featured cards, and the
world grid, then saves `output/entry.png`.

`main.py` is stdlib-only: it copies `output/entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`, which is what the grader runs.

## Run it

```sh
python3 render.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Sources

Stories were gathered from Reuters, Al Jazeera, BBC, DW, and NPR coverage
of 26 November 2026, plus PowerOutage.us and market data for the storm
and Wall Street cards. Headlines are the author's own paraphrases;
figures are rounded where the reporting differed between outlets.

## Competition

make.fun bounty: Sum up 26 November's world news in one image

https://make.fun/bounty/news-image-20261126

# The World in One Day · Saturday 28 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/Andy-6969/world-front-1128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261128/Andy-6969/world-front-1128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Our entry for the [make.fun](https://make.fun/bounty/news-image-20261128) bounty "Sum up 28 November's world news in one image".

A single drawn broadsheet of Saturday 28 November 2026: three lead stories (Taiwan's local elections,
the school blast in Afghanistan's Kunar province, Russia's claim of 1,246 drones downed), ten pictured
cards, 33 one-line briefs each with its outlet, the day in numbers, a UTC clock strip, a locator map
keyed by story number, a "how sure" tag on each story, and a closing note that restates the key facts
and names the other days' news that was left out. 46 stories across 11 regions in all. Every line is
traced to its reporting in [docs/sources.md](docs/sources.md).

![The 28 November 2026 page](entry.png)

## How it runs

`node main.ts` runs offline in the contest sandbox and copies the committed `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), so both contest runs give identical bytes.

## How the picture is made

All art is SVG written by hand in Python: no photographs, no image models.

- `front/edition.py` – the day's stories, their places, sources and how sure each one is
- `front/art.py` – the drawn scenes, built from a handful of SVG primitives
- `front/page.py` – composes the HTML page and writes the source ledger
- `front/atlas.py` – the locator map (Natural Earth 1:110m land, public domain)
- `front/style.css` – type sizes chosen to stay readable at 300–480 px
- `front/draw.ps1` + `front/export.py` – headless Chrome screenshot at 2x, scaled to 1024 px

To redraw on Windows: install Python with Pillow and Google Chrome, put
[`ne_110m_land.geojson`](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson)
in a folder, set `NE_DIR` to it and run `./front/draw.ps1`.

[MIT License](LICENSE)

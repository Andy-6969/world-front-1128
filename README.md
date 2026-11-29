# The World in One Day · Saturday 28 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/Andy-6969/world-front-1128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261128/Andy-6969/world-front-1128/reward.svg)](https://make.fun/bounty/news-image-20261128)

An entry for the [make.fun](https://make.fun/bounty/news-image-20261128) bounty "Sum up 28 November's world news in one image".

One illustrated front page with 35 stories from 10 regions, every one of them from Saturday 28 November 2026:
three lead stories with drawn scenes (Taiwan's local elections, the Kunar school blast, Russia's 1,246-drone claim),
ten pictured stories, 22 one-line briefs, a numbered world map, the day in numbers, a UTC timeline,
a tag for how sure each story is, and a date check naming what was left out because it belongs to
another day. The [source ledger](docs/sources.md) links the reporting behind every line.

![The 28 November world front page](entry.png)

## Build and run

The contest runs `node main.ts` offline; it copies the committed `entry.png` to `/output/entry.png`
(or to `MAKEFUN_OUTPUT_DIR`), so both runs write the same bytes.

To redraw the page on Windows you need Python with Pillow and Google Chrome. Put Natural Earth's
public-domain [110m land GeoJSON](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson)
in a folder, point `NE_DIR` at it, and run `./tools/render.ps1` in PowerShell.

- `tools/stories.py` holds the edition: every story, its place, status and source.
- `tools/scenes.py` draws the pictures as flat SVG. No photos and no generated images are used.
- `tools/build.py` lays out the page; `tools/front.css` styles it.

[MIT License](LICENSE)

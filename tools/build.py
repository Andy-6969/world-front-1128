"""Lay out the 28 November 2026 front page as one HTML document."""
from collections import Counter
from html import escape
from pathlib import Path

from scenes import DRAW
from stories import (BRIEFS, DATE, FEATURES, HEROES, LEFT_OUT_EARLIER, LEFT_OUT_LATER,
                     NUMBERS, REGIONS, SHORT, SUBHEAD, TIMELINE)
from worldmap import land_paths, projector

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
CSS = Path(__file__).with_name("front.css").read_text(encoding="utf-8")
PICTURED = HEROES + FEATURES
STORIES = PICTURED + BRIEFS
FIELDS = len({s.field for s in STORIES})
DAY = DATE.split()[0]                      # "Saturday"
DAY_MONTH = " ".join(DATE.split()[:3])     # "Saturday 28 November"


def status(s):
    cls = s.status.lower().replace(" ", "-")
    return f'<span class="st {cls}">{s.status}</span>'


def pin(n, region):
    return f'<i class="num" style="background:{REGIONS[region][1]}">{n}</i>'


def hero(n, s):
    return (f'<article class="hero">'
            f'<div class="pic">{DRAW[s.art]()}{pin(n, s.region)}<b class="place">{escape(s.place)}</b>'
            f'<b class="badge">{escape(s.badge)}</b></div>'
            f'<div class="txt"><p class="kick" style="color:{REGIONS[s.region][1]}">'
            f'{REGIONS[s.region][0]} · {s.field}</p>'
            f'<h3>{escape(s.headline)}</h3><p class="dek">{escape(s.dek)}</p>'
            f'<p class="why"><b>WHY IT MATTERS</b> {escape(s.why)}</p>'
            f'<p class="src">{escape(s.credit)}{status(s)}</p></div></article>')


def feature(n, s):
    return (f'<article class="feat">'
            f'<div class="pic">{DRAW[s.art]()}{pin(n, s.region)}<b class="place">{escape(s.place)}</b>'
            f'<b class="badge">{escape(s.badge)}</b></div>'
            f'<div class="txt"><p class="kick" style="color:{REGIONS[s.region][1]}">{s.field}</p>'
            f'<h4>{escape(s.headline)}</h4><p class="dek">{escape(s.dek)}</p>'
            f'<p class="src">{escape(s.credit.split(" · ")[0])}{status(s)}</p></div></article>')


def brief(n, s):
    tag = status(s) if s.status == "CLAIM" else ""
    return f'<li>{pin(n, s.region)}<b>{escape(s.place)}</b> {escape(SHORT[s.place])}{tag}</li>'


def world_map(w, h):
    project = projector(w, h)
    marks = []
    for n, s in enumerate(STORIES, 1):
        if s.region == "sp":
            continue
        x, y = project(s.lon, s.lat)
        color = REGIONS[s.region][1]
        if n <= len(PICTURED):
            marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{color}" stroke="#fff" stroke-width="1.5"/>'
                         f'<text x="{x:.1f}" y="{y + 3.3:.1f}" text-anchor="middle" class="pn">{n}</text>')
        else:
            marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{color}" stroke="#fff" stroke-width=".8"/>')
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="World map of the day\'s stories"><rect width="{w}" height="{h}" fill="#d6e6f2"/>'
            f'<path d="{land_paths(w, h)}" fill="#efe4cc" stroke="#b9a582" stroke-width=".8"/>'
            + "".join(marks) + "</svg>")


def page():
    regions = Counter(s.region for s in STORIES)
    pills = "".join(f'<span style="background:{REGIONS[r][1]}">{REGIONS[r][0]} {regions[r]}</span>'
                    for r in REGIONS if regions[r])
    timeline = "".join(f'<span><b>{t}</b> {escape(label)}</span>' for t, label in TIMELINE)
    numbers = "".join(f'<div><b>{escape(v)}</b><span>{escape(label)}</span></div>' for v, label in NUMBERS)
    heroes = "".join(hero(i, s) for i, s in enumerate(HEROES, 1))
    feats = "".join(feature(i, s) for i, s in enumerate(FEATURES, len(HEROES) + 1))
    start = len(PICTURED) + 1
    briefs = "".join(brief(i, s) for i, s in enumerate(BRIEFS, start))
    earlier = " · ".join(f'{escape(t)} <b>{d}</b>' for t, d in LEFT_OUT_EARLIER)
    later = " · ".join(f'{escape(t)} <b>{d}</b>' for t, d in LEFT_OUT_LATER)
    leads = " · ".join(escape(line) for line in SUBHEAD)
    head = DATE.rsplit(" ", 1)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{DATE}</title><style>{CSS}</style></head>
<body>
<div class="top"><span>THE WORLD IN ONE DAY</span>
  <span>{len(STORIES)} STORIES · {len(regions)} REGIONS · {FIELDS} FIELDS · ALL FROM {DATE.upper()}</span></div>
<h1>{head[0]} <em>{head[1]}</em></h1>
<p class="sub">{leads}</p>
<div class="pills">{pills}</div>
<div class="tl"><strong>{DAY.upper()} IN UTC</strong>{timeline}</div>
<section class="row1">{heroes}<aside class="nums"><h2>THE DAY IN NUMBERS</h2>{numbers}</aside></section>
<section class="row2">{feats}</section>
<section class="row3">
  <div class="also"><h2>ALSO ON {DAY_MONTH.upper()} · {len(BRIEFS)} MORE STORIES</h2><ol>{briefs}</ol></div>
  <div class="map"><h2>WHERE IT HAPPENED</h2>{world_map(220, 118)}</div>
</section>
<footer>
  <div class="check"><b class="lbl">DATE CHECK</b><p>Every story here happened or was first reported on <b>{DATE}</b>.
  <br><span class="lo">Left out, other days:</span> {earlier} · {later}</p></div>
  <p class="how"><b>HOW SURE</b> <span class="st official">OFFICIAL</span> an authority's own record
  <span class="st reported">REPORTED</span> carried by named outlets <span class="st on-record">ON RECORD</span> a named person said it
  <span class="st claim">CLAIM</span> one side's account <span class="r">Drawn scenes, not photos</span></p>
</footer>
</body></html>"""


def source_notes():
    lines = ["# Sources and date check", "",
             f"Each story happened, or was first reported, on {DATE}.", ""]
    for n, s in enumerate(STORIES, 1):
        lines.append(f"{n}. **{s.place} · {s.status}.** {s.headline}. {s.dek} [{s.credit}]({s.url})")
    lines += ["", "Left out because they belong to another day: "
              + "; ".join(f"{t} ({d} Nov)" for t, d in LEFT_OUT_EARLIER + LEFT_OUT_LATER) + ".", "",
              "Map geometry: [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "front.html").write_text(page(), encoding="utf-8", newline="\n")
    (ROOT / "docs" / "sources.md").write_text(source_notes(), encoding="utf-8", newline="\n")
    print(f"{DATE}: {len(STORIES)} stories, {len(set(s.region for s in STORIES))} regions, {FIELDS} fields")

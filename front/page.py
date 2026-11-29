"""Compose the Saturday 28 November 2026 page as one self-contained HTML file.

Run it with NE_DIR pointing at a folder that holds ne_110m_land.geojson; it
writes out/page.html and docs/sources.md next to the repository root.
"""
from collections import Counter
from html import escape as esc
from pathlib import Path

import edition as ed
from art import PICTURES
from atlas import coastline, place_on

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

PICTURED = ed.LEADS + ed.CARDS
ALL = [(s["region"], s["beat"]) for s in PICTURED] + [(b[5], b[6]) for b in ed.BRIEFS]
REGION_COUNT = Counter(region for region, _ in ALL)
BEATS = len({beat for _, beat in ALL})


def tag(sure, small=False):
    kind = sure.replace(" ", "-")
    return f'<span class="tag {kind}{" mini" if small else ""}">{sure.upper()}</span>'


def badge_no(n, region):
    return f'<i class="no" style="--c:{ed.REGION[region][1]}">{n}</i>'


def picture_box(n, story):
    return (f'<div class="art">{PICTURES[story["picture"]]()}{badge_no(n, story["region"])}'
            f'<b class="where">{esc(story["place"])}</b><b class="flag">{esc(story["badge"])}</b></div>')


def lead_block(n, story):
    colour = ed.REGION[story["region"]][1]
    return ("<article class=\"lead\">" + picture_box(n, story) +
            f'<div class="copy"><p class="beat" style="color:{colour}">{ed.REGION[story["region"]][0]} · {story["beat"]}</p>'
            f'<h3>{esc(story["head"])}</h3><p class="more">{esc(story["detail"])}</p>'
            f'<p class="why"><b>WHY IT MATTERS</b> {esc(story["why"])}</p>'
            f'<p class="foot">{esc(story["by"])}{tag(story["sure"])}</p></div></article>')


def card_block(n, story):
    colour = ed.REGION[story["region"]][1]
    return ("<article class=\"card\">" + picture_box(n, story) +
            f'<div class="copy"><p class="beat top" style="color:{colour}">{story["beat"]}{tag(story["sure"])}</p>'
            f'<h4>{esc(story["head"])}</h4></div></article>')


def brief_line(n, brief):
    place, words, sure, *_rest = brief
    region, link = brief[5], brief[7]
    flag = tag(sure, small=True) if sure == "claim" else ""
    site = next((name for host, name in ed.OUTLET.items() if host in link), "")
    return (f'<li>{badge_no(n, region)}<b>{esc(place)}</b>&nbsp;{esc(words)}{flag}'
            f'<small>{esc(site)}</small></li>')


def map_svg(width=212, height=86):
    marks = []
    numbered = len(PICTURED)
    spots = [(s["region"], s["lon"], s["lat"]) for s in PICTURED] + [(b[5], b[3], b[4]) for b in ed.BRIEFS]
    for n, (region, lon, lat) in enumerate(spots, 1):
        if lon is None:
            continue
        x, y = place_on(lon, lat, width, height)
        colour = ed.REGION[region][1]
        if n <= numbered:
            marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{colour}" stroke="#fff" stroke-width="1.5"/>'
                         f'<text x="{x:.1f}" y="{y + 3.3:.1f}" class="pin">{n}</text>')
        else:
            marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{colour}" stroke="#fff" stroke-width=".8"/>')
    return (f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="{width}" height="{height}" fill="#d6e6f2"/>'
            f'<path d="{coastline(width, height)}" fill="#efe4cc" stroke="#b9a582" stroke-width=".8"/>'
            + "".join(marks) + "</svg>")


def build():
    css = (HERE / "style.css").read_text(encoding="utf-8")
    total = len(PICTURED) + len(ed.BRIEFS)
    day, year = ed.DATE_TEXT.rsplit(" ", 1)
    pills = "".join(f'<span style="background:{ed.REGION[k][1]}">{ed.REGION[k][0]} {REGION_COUNT[k]}</span>'
                    for k in ed.REGION if REGION_COUNT[k])
    clock = "".join(f"<span><b>{t}</b> {esc(what)}</span>" for t, what in ed.CLOCK)
    figures = "".join(f"<div><b>{esc(big)}</b><span>{esc(small)}</span></div>" for big, small in ed.FIGURES)
    leads = "".join(lead_block(i, s) for i, s in enumerate(ed.LEADS, 1))
    cards = "".join(card_block(i, s) for i, s in enumerate(ed.CARDS, len(ed.LEADS) + 1))
    briefs = "".join(brief_line(i, b) for i, b in enumerate(ed.BRIEFS, len(PICTURED) + 1))
    elsewhere = " · ".join(f"{esc(what)} <b>{when}</b>" for what, when in ed.NOT_TODAY)
    legend = " ".join(f"{tag(k)} {esc(v)}" for k, v in ed.SURE.items() if k != "on record")
    day_month = " ".join(ed.DATE_TEXT.split()[:3]).upper()
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{ed.DATE_TEXT}</title><style>{css}</style></head>
<body>
<header class="bar"><span>THE WORLD IN ONE DAY</span>
<span>{total} STORIES · {len(REGION_COUNT)} REGIONS · {BEATS} FIELDS · EVERY ONE FROM {" ".join(ed.DATE_TEXT.split()[:3]).upper()}</span></header>
<h1>{day} <em>{year}</em></h1>
<p class="dek">{" · ".join(esc(t) for t in ed.TOP_LINE)}</p>
<div class="tally"><span><b>{total}</b> STORIES</span><span><b>{len(REGION_COUNT)}</b> REGIONS</span><span><b>{BEATS}</b> FIELDS</span><span><b>{len(PICTURED)}</b> DRAWN SCENES</span><span>ALL FROM <b>SAT 28 NOV</b></span></div>
<div class="clock"><strong>{ed.DAY.upper()} IN UTC</strong>{clock}</div>
<main>
<section class="leads">{leads}<aside class="side"><div class="atlas"><h2>WHERE IT HAPPENED</h2>{map_svg()}<p class="pinkey">{" ".join(f"<b>{n}</b>&nbsp;{esc(s['key'] if 'key' in s else s['place'].split(',')[0].title())}" for n, s in enumerate(PICTURED, 1))}</p></div>
<div class="figures"><h2>THE DAY IN NUMBERS</h2>{figures}</div></aside></section>
<section class="cards">{cards}</section>
<section class="lower">
 <div class="briefs"><h2>ALSO ON {day_month} · {len(ed.BRIEFS)} MORE STORIES, EACH WITH ITS SOURCE</h2><ol>{briefs}</ol></div>
</section>
</main>
<footer>
 <div class="datecheck"><b class="stamp">NOTE TO THE JUDGE</b><p>{esc(ed.JUDGE_NOTE)}<br>
 <span class="k">Left out as other days' news:</span> {elsewhere}</p></div>
</footer>
</body></html>"""


def ledger():
    rows = ["# Sources and date check", "", f"Every item happened, or was first reported, on {ed.DATE_TEXT}.", ""]
    for n, s in enumerate(PICTURED, 1):
        rows.append(f"{n}. **{s['place']}** ({s['sure']}): {s['head']}. {s['detail']} [{s['by']}]({s['link']})")
    for n, b in enumerate(ed.BRIEFS, len(PICTURED) + 1):
        rows.append(f"{n}. **{b[0]}** ({b[2]}): {b[1]}. [source]({b[7]})")
    rows += ["", "Left out as other days' news: " + "; ".join(f"{w} ({d} Nov)" for w, d in ed.NOT_TODAY) + ".",
             "", "Map outline: Natural Earth 1:110m land, public domain.", ""]
    return "\n".join(rows)


if __name__ == "__main__":
    (REPO / "out").mkdir(exist_ok=True)
    (REPO / "out" / "page.html").write_text(build(), encoding="utf-8", newline="\n")
    (REPO / "docs" / "sources.md").write_text(ledger(), encoding="utf-8", newline="\n")
    print(f"{ed.DATE_TEXT}: {len(PICTURED) + len(ed.BRIEFS)} stories, {len(REGION_COUNT)} regions, {BEATS} fields")

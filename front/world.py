"""A second layout of Saturday 28 November 2026: one large world map is the picture.

Twelve big-type callouts sit above and below the map, each tied by a line to
its numbered pin, with the lead story as a banner and twelve one-liners under
it. Fewer stories than page.py, but every line is meant to read at 300 px.
Writes out/page.html (the file draw.ps1 screenshots).
"""
from html import escape as esc
from pathlib import Path

import edition as ed
from atlas import coastline, place_on  # noqa: F401  (coastline kept for page.py parity)

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

W, MAP_TOP, MAP_H = 1000, 302, 336
CARD_W, CARD_H, GAP = 160, 120, 8

LEAD = ("TAIWAN VOTES", "KMT keeps Taipei; the DPP wins 10 of 22 races, its best local result in a decade",
        121.56, 25.03, "asia_e", "reported")

# place, headline, lon, lat, region, how sure
TOP = [
    ("LOS ANGELES", "M5.0 quake shakes Los Angeles", -118.4, 33.9, "n_am", "official"),
    ("TIRANA, ALBANIA", "Protest clashes: 35 hurt", 19.82, 41.33, "europe", "official"),
    ("CRETE, GREECE", "About 1,000 migrants land", 24.8, 35.2, "europe", "official"),
    ("JERUSALEM", "Netanyahu offers rival first PM turn", 35.21, 31.77, "mideast", "on record"),
    ("MOSCOW", "Russia claims 1,246 drones downed", 37.6, 55.75, "rus_ukr", "claim"),
    ("KUNAR", "Blast by a school kills 10 pupils", 71.15, 34.87, "asia_s", "official"),
]
BOTTOM = [
    ("FALKLANDS", "UN court rejects Argentina oil bid", -59.5, -51.7, "lat_am", "official"),
    ("MONTEVIDEO", "Palmeiras win the Libertadores 1-0", -56.16, -34.9, "lat_am", "reported"),
    ("GAZA CITY", "Strike on MSF clinic kills 2 guards", 34.45, 31.5, "mideast", "reported"),
    ("MYANMAR", "Air strike on a wedding kills 21", 97.0, 19.75, "asia_se", "reported"),
    ("MELBOURNE", "Victoria votes Labor out of power", 144.96, -37.81, "oceania", "reported"),
    ("IN ORBIT", "China's space crews swap on Tiangong", None, None, "space", "official"),
]

ALSO = [
    ("Kamchatka", "Deep M6.7 quake, no damage"), ("Bologna", "Spain reach Davis Cup final"),
    ("South Africa", "Mlambo-Ngcuka buried"), ("Honduras", "Bus crash kills 9"),
    ("Peru, Ecuador", "El Niño floods, 400 rescued"), ("Baghdad", "Iran warns Iraq over US"),
    ("Russia, Ukraine", "Strikes on energy sites"), ("Iran", "Bootleg alcohol kills 20+"),
    ("Manchester", "Brentford beat Man Utd 4-0"), ("New York", "Macy's parade, 2 days late"),
    ("Khartoum", "Clean-up as rubbish piles up"), ("Christchurch", "NZ lead India in 2nd Test"),
]

TAG = {"official": "#2e7d32", "reported": "#1565c0", "on record": "#6a1b9a", "claim": "#d84315"}


def land_path():
    """Land outline split wherever a ring jumps across the map edge, so no stray lines cross it."""
    import json
    import os
    land = json.loads(Path(os.environ["NE_DIR"], "ne_110m_land.geojson").read_text(encoding="utf-8"))
    parts = []
    for feature in land["features"]:
        geo = feature["geometry"]
        rings = [geo["coordinates"][0]] if geo["type"] == "Polygon" else [poly[0] for poly in geo["coordinates"]]
        for ring in rings:
            run, last = [], None
            for lon, lat in ring:
                if lat < -58:
                    continue
                x, y = place_on(lon, lat, W, MAP_H)
                if last and abs(x - last[0]) > W / 3:
                    if len(run) > 2:
                        parts.append("M" + " L".join(run))
                    run = []
                run.append(f"{x:.1f},{y:.1f}")
                last = (x, y)
            if len(run) > 2:
                parts.append("M" + " L".join(run) + "Z")
    return " ".join(parts)


def colour(region):
    return ed.REGION[region][1]


def card_x(i):
    return 12 + i * (CARD_W + GAP) + 4


def card(n, item, x, y):
    place, head, _lon, _lat, region, sure = item
    return (f'<article class="call" style="left:{x}px;top:{y}px;--c:{colour(region)}">'
            f'<p class="where"><i>{n}</i>{esc(place)}</p><h3>{esc(head)}</h3>'
            f'<b class="sure" style="background:{TAG[sure]}">{sure.upper()}</b></article>')


def pin_xy(lon, lat):
    x, y = place_on(lon, lat, W, MAP_H)
    return x + 12, y + MAP_TOP


def board():
    lines, pins, cards = [], [], []
    rows = [(TOP, 174, True), (BOTTOM, MAP_TOP + MAP_H + 8, False)]
    n = 2
    for items, y, above in rows:
        for i, item in enumerate(items):
            x = card_x(i)
            cards.append(card(n, item, x, y))
            lon, lat, region = item[2], item[3], item[4]
            if lon is not None:
                px, py = pin_xy(lon, lat)
                cx = x + CARD_W / 2
                cy = y + CARD_H if above else y
                lines.append(f'<path d="M{cx:.0f},{cy:.0f} L{px:.1f},{py:.1f}" stroke="{colour(region)}" '
                             f'stroke-width="2.2" fill="none" opacity=".85"/>')
                pins.append((px, py, n, colour(region)))
            n += 1
    lx, ly = pin_xy(LEAD[2], LEAD[3])
    marks = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{c}" stroke="#fff" stroke-width="2.5"/>'
                    f'<text x="{x:.1f}" y="{y + 5:.1f}" class="pnum">{k}</text>' for x, y, k, c in pins)
    lead_mark = (f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="16" fill="{colour(LEAD[4])}" stroke="#ffd23f" stroke-width="3.5"/>'
                 f'<text x="{lx:.1f}" y="{ly + 6:.1f}" class="pnum big">1</text>')
    land = land_path()
    svg = (f'<svg class="sheet" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg">'
           f'<rect x="12" y="{MAP_TOP}" width="{W}" height="{MAP_H}" rx="6" fill="#cfe3f1"/>'
           f'<g transform="translate(12,{MAP_TOP})"><path d="{land}" fill="#f1e6cd" stroke="#a8916a" stroke-width="1"/></g>'
           f'<text x="24" y="{MAP_TOP + MAP_H - 12}" class="maptag">WHERE IT HAPPENED · PIN NUMBERS MATCH THE STORIES</text>'
           + "".join(lines) + marks + lead_mark + "</svg>")
    return svg + "".join(cards)


def build():
    css = (HERE / "world.css").read_text(encoding="utf-8")
    total = 1 + len(TOP) + len(BOTTOM) + len(ALSO)
    also = "".join(f"<li><b>{esc(p)}</b> {esc(w)}</li>" for p, w in ALSO)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{ed.DATE_TEXT}</title><style>{css}</style></head>
<body>
<header class="bar"><span>THE WORLD IN ONE DAY</span><span>{total} STORIES · 11 REGIONS · ALL FROM ONE DAY</span></header>
<h1>Saturday 28 November <em>2026</em></h1>
<p class="lead"><b class="badge">1 · {LEAD[0]}</b>{esc(LEAD[1])}</p>
{board()}
<section class="also"><h2>ALSO ON SATURDAY 28 NOVEMBER</h2><ul>{also}</ul></section>
<p class="check"><b>DATE CHECK</b> All {total} stories happened or were first reported on Saturday 28 November 2026.
Left out as other days' news: Black Friday sales, a US bank failure, Uganda's Ebola trial (Fri 27); Spain's election (Sun 29).</p>
</body></html>"""


if __name__ == "__main__":
    (REPO / "out").mkdir(exist_ok=True)
    (REPO / "out" / "page.html").write_text(build(), encoding="utf-8", newline="\n")
    print("world layout written")

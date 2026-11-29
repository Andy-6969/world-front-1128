"""Flat vector scenes drawn for each pictured story. No photos, no generated art."""
import math

INK = "#14213d"
FONT = 'font-family="Bahnschrift" font-weight="700"'


def frame(w, h, body, defs=""):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<defs>{defs}</defs>{body}</svg>')


def sky(id_, top, bottom):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>'
            f'</linearGradient>')


def skyline(y, color, seed=3, x0=0, x1=320, maxh=40):
    out, x, k = [], x0, seed
    while x < x1:
        k = (k * 37 + 11) % 97
        w = 12 + k % 14
        h = 12 + (k * 7) % maxh
        out.append(f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{color}"/>')
        x += w + 2
    return "".join(out)


# ---------------------------------------------------------------- heroes 320x130

def vote(w=320, h=130):
    # Taipei 101 behind a ballot box; seat tally squares on the right.
    tower = "".join(f'<path d="M{150 - 9 + i}  {92 - i * 11}h{18 - 2 * i}l-3 -11h{-12 + 2 * i}z" fill="#3b6e8f"/>'
                    for i in range(6))
    tally = []
    for i in range(22):
        col = "#1b8f3a" if i < 10 else ("#1e4fa3" if i < 21 else "#9e9e9e")
        tally.append(f'<rect x="{214 + (i % 11) * 9}" y="{22 + (i // 11) * 10}" width="7.5" height="8" fill="{col}"/>')
    body = (
        f'<rect width="{w}" height="{h}" fill="url(#skyV)"/>'
        + skyline(100, "#9fb7c9", seed=5, maxh=36) + tower +
        f'<rect x="148" y="18" width="4" height="10" fill="#3b6e8f"/>'
        f'<rect y="100" width="{w}" height="30" fill="#7c9a6a"/>'
        f'<rect x="40" y="70" width="80" height="50" rx="3" fill="#b42318"/>'
        f'<rect x="56" y="70" width="48" height="5" fill="#5d0f0a"/>'
        f'<path d="M64 70V44h32v26" fill="#fff" stroke="#999"/>'
        f'<path d="M72 56l6 7 12-14" stroke="#1b8f3a" stroke-width="4" fill="none" stroke-linecap="round"/>'
        f'<text x="80" y="104" {FONT} font-size="15" fill="#fff" text-anchor="middle">VOTE</text>'
        f'<rect x="208" y="14" width="108" height="54" rx="3" fill="#fffdf8" opacity=".95"/>'
        + "".join(tally) +
        f'<text x="214" y="57" {FONT} font-size="11" fill="#1b8f3a">DPP 10</text>'
        f'<text x="258" y="57" {FONT} font-size="11" fill="#1e4fa3">KMT+ 12</text>'
    )
    return frame(w, h, body, sky("skyV", "#cfe3f1", "#eef4f8"))


def blast(w=320, h=130):
    smoke = "".join(f'<circle cx="{232 + (k % 3) * 14 - k * 3}" cy="{60 - k * 9}" r="{12 + k * 3}" '
                    f'fill="#5f5a55" opacity="{0.9 - k * 0.12:.2f}"/>' for k in range(6))
    body = (
        f'<rect width="{w}" height="{h}" fill="url(#skyB)"/>'
        f'<path d="M0 74l40-26 36 18 50-34 46 30 40-22 58 28 50-24v86H0z" fill="#8f8a6e"/>'
        f'<rect y="96" width="{w}" height="34" fill="#c9b48a"/>'
        f'<rect x="40" y="62" width="130" height="38" fill="#f3e6cc" stroke="#8d6e4a" stroke-width="2"/>'
        f'<path d="M34 64l71-20 71 20z" fill="#9e3b2b"/>'
        + "".join(f'<rect x="{50 + i * 22}" y="72" width="14" height="12" fill="#5d7a99"/>' for i in range(5)) +
        f'<rect x="96" y="84" width="16" height="16" fill="#6d4c41"/>'
        f'<rect x="78" y="48" width="56" height="12" fill="#fff" stroke="#8d6e4a"/>'
        f'<text x="106" y="57.5" {FONT} font-size="9" fill="{INK}" text-anchor="middle">SCHOOL</text>'
        f'<rect x="206" y="74" width="40" height="26" fill="#bba27a"/>'
        f'<path d="M204 74l10-8 8 6 10-10 8 8 6-4v8z" fill="#6b5a44"/>'
        + smoke +
        f'<path d="M226 80l8-16 4 12 12-10-4 14 14-2-12 10 10 8-14-2 2 12-8-10-8 10 1-12-12 3 9-9z" fill="#ff7043"/>'
        f'<path d="M232 80l4-8 2 6 6-5-2 7 7-1-6 5 5 4-7-1 1 6-4-5-4 5 0-6-6 1 5-4z" fill="#ffeb3b"/>'
        f'<rect x="262" y="88" width="46" height="20" rx="3" fill="#fff" stroke="#999"/>'
        f'<rect x="282" y="80" width="26" height="10" fill="#fff" stroke="#999"/>'
        f'<path d="M272 92h8M276 88v8" stroke="#d32f2f" stroke-width="3"/>'
        f'<circle cx="272" cy="109" r="5" fill="{INK}"/><circle cx="298" cy="109" r="5" fill="{INK}"/>'
    )
    return frame(w, h, body, sky("skyB", "#dbe7ef", "#f2ead8"))


def drones(w=320, h=130):
    stars = "".join(f'<circle cx="{(i * 53) % 320}" cy="{(i * 29) % 60 + 4}" r=".9" fill="#fff"/>' for i in range(24))
    lit = "".join(f'<rect x="{6 + (i * 23) % 300}" y="{98 + (i * 7) % 20}" width="3" height="4" fill="#ffd54f"/>'
                  for i in range(30))
    drone_shapes = []
    for i, (x, y) in enumerate([(40, 26), (82, 40), (128, 22), (176, 36), (224, 18), (268, 34), (300, 14)]):
        drone_shapes.append(f'<g transform="translate({x} {y})"><path d="M-9 0h18M0-3l-6 6M0-3l6 6" stroke="#cfd8dc" '
                            f'stroke-width="2.2" stroke-linecap="round"/><circle r="2.4" fill="#cfd8dc"/></g>')
    trails = "".join(f'<path d="M{x} 96Q{x + 6} 60 {x + dx} {y}" stroke="#ffcc80" stroke-width="1.4" fill="none" opacity=".8"/>'
                     for x, dx, y in [(70, 12, 42), (150, 26, 38), (240, 28, 36)])
    bursts = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9800"/><circle cx="{x}" cy="{y}" r="3.5" fill="#ffeb3b"/>'
                     for x, y in [(82, 40), (176, 36), (268, 34)])
    body = (
        f'<rect width="{w}" height="{h}" fill="url(#skyD)"/>' + stars +
        skyline(122, "#16203a", seed=9, maxh=44) + lit +
        f'<path d="M150 122V84h6V70h4l6-8 6 8h4v14h6v38z" fill="#1d2a4a"/>'
        f'<path d="M160 62l6-10 6 10z" fill="#c62828"/>'
        + trails + "".join(drone_shapes) + bursts
    )
    return frame(w, h, body, sky("skyD", "#0a1330", "#2a3d6b"))


# ---------------------------------------------------------------- features 200x80

def ballot(w=200, h=80):
    cols = "".join(f'<rect x="{54 + i * 14}" y="36" width="6" height="30" fill="#e8dcc0"/>' for i in range(7))
    body = (f'<rect width="{w}" height="{h}" fill="#dbe8f3"/>'
            f'<path d="M100 8a26 14 0 0 1 26 14H74A26 14 0 0 1 100 8z" fill="#c9b27f"/>'
            f'<rect x="46" y="22" width="108" height="14" fill="#d9c495"/>' + cols +
            f'<rect x="40" y="66" width="120" height="8" fill="#b89f6c"/>'
            f'<rect x="158" y="34" width="30" height="34" rx="2" fill="#1565c0"/>'
            f'<path d="M163 34V18h20v16" fill="#fff" stroke="#999"/>'
            f'<path d="M167 26l4 4 8-9" stroke="#1565c0" stroke-width="3" fill="none"/>'
            f'<rect x="8" y="12" width="36" height="20" rx="3" fill="#c62828"/>'
            f'<text x="26" y="26" {FONT} font-size="11" fill="#fff" text-anchor="middle">12 YRS</text>'
            f'<path d="M10 22h32" stroke="#fff" stroke-width="2" opacity=".0"/>'
            f'<path d="M8 12l36 20" stroke="#fff" stroke-width="2.5"/>')
    return frame(w, h, body)


def rotation(w=200, h=80):
    body = (f'<rect width="{w}" height="{h}" fill="#f3ead8"/>'
            f'<rect x="20" y="58" width="160" height="8" fill="#8d6e4a"/>'
            f'<rect x="36" y="40" width="22" height="18" rx="3" fill="#1e4fa3"/><rect x="36" y="22" width="22" height="20" rx="3" fill="#1e4fa3"/>'
            f'<rect x="142" y="40" width="22" height="18" rx="3" fill="#455a64"/><rect x="142" y="22" width="22" height="20" rx="3" fill="#455a64"/>'
            f'<path d="M70 26a34 18 0 0 1 60 0" stroke="#b42318" stroke-width="4" fill="none"/>'
            f'<path d="M130 26l-10-2 6 9z" fill="#b42318"/>'
            f'<path d="M130 50a34 18 0 0 1-60 0" stroke="#b42318" stroke-width="4" fill="none"/>'
            f'<path d="M70 50l10 2-6-9z" fill="#b42318"/>'
            f'<text x="100" y="43" {FONT} font-size="13" fill="{INK}" text-anchor="middle">PM</text>'
            f'<text x="47" y="16" {FONT} font-size="9" fill="{INK}" text-anchor="middle">1ST</text>'
            f'<text x="153" y="16" {FONT} font-size="9" fill="{INK}" text-anchor="middle">2ND</text>')
    return frame(w, h, body)


def wedding(w=200, h=80):
    flags = "".join(f'<path d="M{20 + i * 12} 18l6 9 6-9" fill="{c}"/>'
                    for i, c in enumerate(["#e53935", "#fdd835", "#43a047", "#1e88e5", "#e53935", "#fdd835", "#43a047", "#1e88e5", "#e53935"]))
    smoke = "".join(f'<circle cx="{150 + k * 5}" cy="{54 - k * 9}" r="{8 + k * 3}" fill="#555" opacity="{0.85 - k * 0.15:.2f}"/>'
                    for k in range(4))
    body = (f'<rect width="{w}" height="{h}" fill="#e6eef4"/><rect y="64" width="{w}" height="16" fill="#8bab6b"/>'
            f'<path d="M14 18Q66 26 128 18" stroke="#6d4c41" stroke-width="1.5" fill="none"/>' + flags +
            f'<path d="M22 40l38-16 38 16z" fill="#f2c14e"/><rect x="26" y="40" width="68" height="26" fill="#fff3d6"/>'
            f'<rect x="30" y="40" width="3" height="26" fill="#a1887f"/><rect x="87" y="40" width="3" height="26" fill="#a1887f"/>'
            + smoke +
            f'<path d="M140 62l7-12 3 9 9-6-4 10 10 1-9 6 6 6-10-2-3 8-3-8-8 3 5-7z" fill="#ff7043"/>'
            f'<g transform="translate(166 10)" fill="{INK}"><path d="M0 6l18-2 6-4 3 1-4 5 12 1 4-3h2l-2 5 2 5h-2l-4-3-12 1 4 5-3 1-6-4-18-2z"/></g>')
    return frame(w, h, body)


def clinic(w=200, h=80):
    body = (f'<rect width="{w}" height="{h}" fill="#efe7da"/><rect y="66" width="{w}" height="14" fill="#c9b99a"/>'
            f'<rect x="30" y="26" width="110" height="42" fill="#f8f6f1" stroke="#9e9e9e" stroke-width="1.5"/>'
            + "".join(f'<rect x="{40 + i * 24}" y="36" width="14" height="12" fill="#8fa9c0"/>' for i in range(4)) +
            f'<rect x="76" y="52" width="16" height="16" fill="#6d4c41"/>'
            f'<rect x="58" y="12" width="54" height="14" fill="#fff" stroke="#c62828" stroke-width="1.5"/>'
            f'<text x="85" y="23" {FONT} font-size="10" fill="#c62828" text-anchor="middle">CLINIC</text>'
            f'<path d="M126 26l8 10-6 2 8 10" stroke="{INK}" stroke-width="2" fill="none"/>'
            f'<g transform="translate(160 14)"><path d="M-14 0h28M0-4l-9 8M0-4l9 8" stroke="{INK}" stroke-width="2.5" '
            f'stroke-linecap="round"/><circle r="3" fill="{INK}"/></g>'
            f'<path d="M156 22L138 30" stroke="#ff7043" stroke-width="2" stroke-dasharray="3 2"/>')
    return frame(w, h, body)


def rig(w=200, h=80):
    body = (f'<rect width="{w}" height="{h}" fill="#cfdde8"/><rect y="48" width="{w}" height="32" fill="#2f6690"/>'
            f'<path d="M0 58h200M0 70h200" stroke="#5b8fb9" stroke-width="2" stroke-dasharray="12 9"/>'
            f'<path d="M40 48l6-32h8l6 32" fill="none" stroke="#37474f" stroke-width="3"/>'
            f'<path d="M44 30h16M42 40h20" stroke="#37474f" stroke-width="2"/>'
            f'<rect x="26" y="46" width="52" height="7" fill="#455a64"/>'
            f'<rect x="32" y="53" width="5" height="16" fill="#455a64"/><rect x="67" y="53" width="5" height="16" fill="#455a64"/>'
            f'<path d="M54 14l4-6 3 6" fill="#ff7043"/>'
            f'<g transform="rotate(-24 140 26)"><rect x="118" y="14" width="40" height="16" rx="3" fill="#6d4423"/>'
            f'<rect x="135" y="30" width="5" height="34" fill="#7b4d28"/></g>'
            f'<rect x="108" y="44" width="52" height="7" rx="2" fill="#5d3a1f"/>')
    return frame(w, h, body)


def cup(w=200, h=80):
    stripes = "".join(f'<rect x="{i * 25}" y="0" width="12.5" height="{h}" fill="#2e7d32"/>' for i in range(8))
    body = (f'<rect width="{w}" height="{h}" fill="#388e3c"/>' + stripes +
            f'<path d="M0 50h200M100 0v80" stroke="#e8f5e9" stroke-width="1.5" opacity=".7"/>'
            f'<circle cx="100" cy="50" r="14" fill="none" stroke="#e8f5e9" stroke-width="1.5" opacity=".7"/>'
            f'<path d="M30 14h36v10a18 18 0 0 1-36 0z" fill="#ffd54f" stroke="#c49000" stroke-width="2"/>'
            f'<path d="M30 18h-8a8 8 0 0 0 8 10M66 18h8a8 8 0 0 1-8 10" stroke="#c49000" stroke-width="2.5" fill="none"/>'
            f'<rect x="44" y="40" width="8" height="12" fill="#c49000"/><rect x="36" y="52" width="24" height="8" fill="#8d6e63"/>'
            f'<rect x="120" y="14" width="64" height="34" rx="4" fill="{INK}"/>'
            f'<text x="152" y="40" {FONT} font-size="24" fill="#ffd54f" text-anchor="middle">1-0</text>')
    return frame(w, h, body)


def quake(w=200, h=80):
    pts = []
    for i in range(80):
        x = 6 + i * 2.4
        amp = 30 * math.exp(-((i - 30) / 9) ** 2) + 3
        y = 30 + amp * math.sin(i * 1.7) * (1 if i % 2 else -1) * 0.8
        pts.append(f"{x:.1f},{y:.1f}")
    palms = "".join(f'<path d="M{x} 74v-18" stroke="#6d4c41" stroke-width="2"/>'
                    f'<path d="M{x} 56l-8 2M{x} 56l8 2M{x} 56l-6-5M{x} 56l6-5" stroke="#2e7d32" stroke-width="2"/>'
                    for x in (150, 178))
    body = (f'<rect width="{w}" height="{h}" fill="#fff8ee"/>'
            f'<path d="M0 10h200M0 30h200M0 50h200" stroke="#f0d9c6" stroke-width="1"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#c62828" stroke-width="1.8"/>'
            + skyline(76, "#90a4ae", seed=2, x0=0, x1=130, maxh=18) +
            f'<rect y="74" width="{w}" height="6" fill="#e0c9a6"/>' + palms)
    return frame(w, h, body)


def parade(w=200, h=80):
    body = (f'<rect width="{w}" height="{h}" fill="#bfe0f5"/>'
            + skyline(80, "#7d8fa6", seed=4, x0=0, x1=200, maxh=40) +
            f'<rect y="70" width="{w}" height="10" fill="#9e9e9e"/>'
            f'<ellipse cx="60" cy="30" rx="22" ry="16" fill="#e53935"/><path d="M60 46v24" stroke="#555"/>'
            f'<circle cx="52" cy="26" r="3" fill="#fff"/><circle cx="68" cy="26" r="3" fill="#fff"/>'
            f'<ellipse cx="128" cy="24" rx="16" ry="20" fill="#fdd835"/><path d="M128 44v26" stroke="#555"/>'
            f'<path d="M120 26q8 8 16 0" stroke="{INK}" stroke-width="2" fill="none"/>'
            f'<rect x="150" y="8" width="44" height="20" rx="3" fill="#b42318"/>'
            f'<text x="172" y="22.5" {FONT} font-size="12" fill="#fff" text-anchor="middle">100</text>')
    return frame(w, h, body)


def boat(w=200, h=80):
    heads = "".join(f'<circle cx="{44 + i * 9}" cy="44" r="3.6" fill="#6d4c41"/>' for i in range(8))
    body = (f'<rect width="{w}" height="{h}" fill="#e8f1f8"/><rect y="52" width="{w}" height="28" fill="#1f5f8b"/>'
            f'<path d="M0 62h200M0 72h200" stroke="#4f8fc0" stroke-width="2" stroke-dasharray="10 8"/>'
            f'<path d="M150 44l26-26h6v30z" fill="#e0c9a6"/>'
            f'<path d="M34 48h90l-8 12H40z" fill="#90a4ae"/>' + heads +
            f'<rect x="40" y="46" width="76" height="4" fill="#ff9800"/>'
            f'<path d="M138 56h52l-6 8h-42z" fill="#eceff1" stroke="#90a4ae"/>'
            f'<rect x="156" y="48" width="16" height="8" fill="#1565c0"/>')
    return frame(w, h, body)


def station(w=200, h=80):
    stars = "".join(f'<circle cx="{(i * 47) % 200}" cy="{(i * 31) % 80}" r=".8" fill="#fff"/>' for i in range(30))
    panels = "".join(f'<rect x="{x}" y="{y}" width="26" height="12" fill="#1e4fa3" stroke="#90caf9" stroke-width=".8"/>'
                     for x, y in [(52, 20), (52, 46), (122, 20), (122, 46)])
    body = (f'<rect width="{w}" height="{h}" fill="#0b1633"/>' + stars +
            f'<path d="M0 80Q100 56 200 80z" fill="#2e6fb5"/>'
            f'<rect x="78" y="34" width="44" height="10" rx="4" fill="#eceff1"/>'
            f'<rect x="95" y="18" width="10" height="44" rx="4" fill="#cfd8dc"/>'
            f'<path d="M78 39H65M122 39h13M65 26v26M135 26v26" stroke="#b0bec5" stroke-width="2"/>' + panels +
            f'<rect x="160" y="12" width="30" height="20" fill="#01411c"/><rect x="160" y="12" width="8" height="20" fill="#fff"/>'
            f'<circle cx="179" cy="22" r="5" fill="#fff"/><circle cx="181" cy="21" r="4.5" fill="#01411c"/>')
    return frame(w, h, body)


DRAW = {
    "vote": vote, "blast": blast, "drones": drones,
    "ballot": ballot, "rotation": rotation, "wedding": wedding, "clinic": clinic, "rig": rig,
    "cup": cup, "quake": quake, "parade": parade, "boat": boat, "station": station,
}

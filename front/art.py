"""Hand-coded SVG pictures for the pictured stories.

Every scene is built from a few primitives below; nothing is traced from a
photo and no image model is involved. Lead pictures use a 320x130 canvas,
card pictures a 200x80 canvas; both are cropped to fill their slot.
"""
import math

NAVY = "#14213d"
BOLD = 'font-family="Bahnschrift, Segoe UI, sans-serif" font-weight="700"'


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>'


def dot(cx, cy, r, fill, extra=""):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" {extra}/>'


def path(d, fill="none", stroke="", width=0, extra=""):
    line = f' stroke="{stroke}" stroke-width="{width:g}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{line} {extra}/>'


def label(x, y, text, size, fill, anchor="middle"):
    return f'<text x="{x:g}" y="{y:g}" {BOLD} font-size="{size:g}" fill="{fill}" text-anchor="{anchor}">{text}</text>'


def canvas(w, h, parts, gradient=None):
    defs = ""
    if gradient:
        gid, top, bottom = gradient
        defs = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
                f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>'
                f'</linearGradient></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'preserveAspectRatio="xMidYMid slice" aria-hidden="true">{defs}{"".join(parts)}</svg>')


def towers(base, color, left=0, right=320, tallest=40, seed=3):
    """A row of plain blocks standing on y=base, sized by a tiny LCG."""
    out, x, k = [], left, seed
    while x < right:
        k = (k * 37 + 11) % 97
        width = 12 + k % 14
        height = 12 + (k * 7) % tallest
        out.append(rect(x, base - height, width, height, color))
        x += width + 2
    return out


def flame(cx, cy, scale=1.0):
    pts = []
    for i in range(16):
        reach = (16 if i % 2 == 0 else 7) * scale
        a = i * math.pi / 8
        pts.append(f"{cx + reach * math.cos(a):.1f},{cy + reach * math.sin(a):.1f}")
    inner = []
    for i in range(16):
        reach = (8 if i % 2 == 0 else 3.5) * scale
        a = i * math.pi / 8 + 0.2
        inner.append(f"{cx + reach * math.cos(a):.1f},{cy + reach * math.sin(a):.1f}")
    return [f'<polygon points="{" ".join(pts)}" fill="#ff7043"/>',
            f'<polygon points="{" ".join(inner)}" fill="#ffeb3b"/>']


def smoke(x, y, puffs, grey="#5f5a55", step=(4, -9), grow=3, start=11):
    return [dot(x + i * step[0] + (i % 2) * 6, y + i * step[1], start + i * grow, grey,
                f'opacity="{0.9 - i * 0.13:.2f}"') for i in range(puffs)]


def quad(x, y, size, color):
    """A little four-armed drone seen from below."""
    s = size
    return (f'<g transform="translate({x:g} {y:g})" stroke="{color}" stroke-width="2.2" stroke-linecap="round">'
            f'<line x1="{-s}" y1="0" x2="{s}" y2="0"/><line x1="0" y1="-3" x2="{-s * .65:.1f}" y2="3"/>'
            f'<line x1="0" y1="-3" x2="{s * .65:.1f}" y2="3"/></g>' + dot(x, y, 2.4, color))


# ------------------------------------------------------------ lead pictures

def taiwan_vote():
    parts = towers(100, "#a8bfd0", seed=5, tallest=36)
    for step in range(6):  # stacked pagoda segments of a tall tower
        half = 9 - step
        y = 92 - step * 11
        parts.append(path(f"M{150 - half} {y}h{2 * half}l-3 -11h{-2 * half + 6}z", "#3b6e8f"))
    parts += [rect(148, 18, 4, 10, "#3b6e8f"), rect(0, 100, 320, 30, "#7c9a6a"),
              rect(40, 70, 80, 50, "#b42318", 'rx="3"'), rect(56, 70, 48, 5, "#5d0f0a"),
              path("M64 70V44h32v26", "#fff", "#999", 1),
              path("M72 56l6 7 12-14", "none", "#1b8f3a", 4, 'stroke-linecap="round"'),
              label(80, 104, "VOTE", 15, "#fff"),
              rect(206, 14, 110, 34, "#fffdf8", 'rx="3" opacity=".96"')]
    for i in range(22):  # 22 city and county races: 10 to the DPP (green), 12 to the rest
        colour = "#1b8f3a" if i < 10 else "#1e4fa3"
        parts.append(rect(212 + (i % 11) * 9, 19 + (i // 11) * 12, 7.5, 10, colour))
    return canvas(320, 130, [rect(0, 0, 320, 130, "url(#tw)")] + parts, ("tw", "#cfe3f1", "#eef4f8"))


def school_blast():
    parts = [rect(0, 0, 320, 130, "url(#sb)"),
             path("M0 74l40-26 36 18 50-34 46 30 40-22 58 28 50-24v86H0z", "#8f8a6e"),
             rect(0, 96, 320, 34, "#c9b48a"),
             rect(40, 62, 130, 38, "#f3e6cc", 'stroke="#8d6e4a" stroke-width="2"'),
             path("M34 64l71-20 71 20z", "#9e3b2b")]
    parts += [rect(50 + i * 22, 72, 14, 12, "#5d7a99") for i in range(5)]
    parts += [rect(96, 84, 16, 16, "#6d4c41"), rect(78, 48, 56, 12, "#fff", 'stroke="#8d6e4a"'),
              label(106, 57.5, "SCHOOL", 9, NAVY),
              rect(206, 74, 40, 26, "#bba27a"), path("M204 74l10-8 8 6 10-10 8 8 6-4v8z", "#6b5a44")]
    parts += smoke(222, 62, 6, step=(3, -9))
    parts += flame(232, 80, 1.1)
    parts += [rect(262, 88, 46, 20, "#fff", 'rx="3" stroke="#999"'), rect(282, 80, 26, 10, "#fff", 'stroke="#999"'),
              path("M272 92h8M276 88v8", "none", "#d32f2f", 3), dot(272, 109, 5, NAVY), dot(298, 109, 5, NAVY)]
    return canvas(320, 130, parts, ("sb", "#dbe7ef", "#f2ead8"))


def drone_night():
    parts = [rect(0, 0, 320, 130, "url(#dn)")]
    parts += [dot((i * 53) % 320, (i * 29) % 60 + 4, 0.9, "#fff") for i in range(24)]
    parts += towers(122, "#16203a", seed=9, tallest=44)
    parts += [rect(6 + (i * 23) % 300, 98 + (i * 7) % 20, 3, 4, "#ffd54f") for i in range(30)]
    parts += [path("M150 122V84h6V70h4l6-8 6 8h4v14h6v38z", "#1d2a4a"), path("M160 62l6-10 6 10z", "#c62828")]
    for x, dx, y in [(70, 12, 42), (150, 26, 38), (240, 28, 36)]:
        parts.append(path(f"M{x} 96Q{x + 6} 60 {x + dx} {y}", "none", "#ffcc80", 1.4, 'opacity=".8"'))
    for x, y in [(40, 26), (82, 40), (128, 22), (176, 36), (224, 18), (268, 34), (300, 14)]:
        parts.append(quad(x, y, 9, "#cfd8dc"))
    for x, y in [(82, 40), (176, 36), (268, 34)]:
        parts += [dot(x, y, 7, "#ff9800"), dot(x, y, 3.5, "#ffeb3b")]
    return canvas(320, 130, parts, ("dn", "#0a1330", "#2a3d6b"))


# ------------------------------------------------------------ card pictures

def victoria_vote():
    parts = [rect(0, 0, 200, 80, "#dbe8f3"), path("M100 8a26 14 0 0 1 26 14H74A26 14 0 0 1 100 8z", "#c9b27f"),
             rect(46, 22, 108, 14, "#d9c495")]
    parts += [rect(54 + i * 14, 36, 6, 30, "#e8dcc0") for i in range(7)]
    parts += [rect(40, 66, 120, 8, "#b89f6c"), rect(158, 34, 30, 34, "#1565c0", 'rx="2"'),
              path("M163 34V18h20v16", "#fff", "#999", 1),
              path("M167 26l4 4 8-9", "none", "#1565c0", 3)]
    return canvas(200, 80, parts)


def pm_rotation():
    parts = [rect(0, 0, 200, 80, "#f3ead8"), rect(20, 58, 160, 8, "#8d6e4a"),
             rect(36, 40, 22, 18, "#1e4fa3", 'rx="3"'), rect(36, 22, 22, 20, "#1e4fa3", 'rx="3"'),
             rect(142, 40, 22, 18, "#455a64", 'rx="3"'), rect(142, 22, 22, 20, "#455a64", 'rx="3"'),
             path("M70 26a34 18 0 0 1 60 0", "none", "#b42318", 4), path("M130 26l-10-2 6 9z", "#b42318"),
             path("M130 50a34 18 0 0 1-60 0", "none", "#b42318", 4), path("M70 50l10 2-6-9z", "#b42318"),
             label(100, 43, "PM", 13, NAVY)]
    return canvas(200, 80, parts)


def wedding_strike():
    colours = ["#e53935", "#fdd835", "#43a047", "#1e88e5"]
    parts = [rect(0, 0, 200, 80, "#e6eef4"), rect(0, 64, 200, 16, "#8bab6b"),
             path("M14 18Q66 26 128 18", "none", "#6d4c41", 1.5)]
    parts += [path(f"M{20 + i * 12} 18l6 9 6-9", colours[i % 4]) for i in range(9)]
    parts += [path("M22 40l38-16 38 16z", "#f2c14e"), rect(26, 40, 68, 26, "#fff3d6"),
              rect(30, 40, 3, 26, "#a1887f"), rect(87, 40, 3, 26, "#a1887f")]
    parts += smoke(146, 54, 4, grey="#555", step=(5, -9), grow=3, start=8)
    parts += flame(150, 60, 0.75)
    parts.append(f'<g transform="translate(166 10)" fill="{NAVY}">'
                 '<path d="M0 6l18-2 6-4 3 1-4 5 12 1 4-3h2l-2 5 2 5h-2l-4-3-12 1 4 5-3 1-6-4-18-2z"/></g>')
    return canvas(200, 80, parts)


def gaza_clinic():
    parts = [rect(0, 0, 200, 80, "#efe7da"), rect(0, 66, 200, 14, "#c9b99a"),
             rect(30, 26, 110, 42, "#f8f6f1", 'stroke="#9e9e9e" stroke-width="1.5"')]
    parts += [rect(40 + i * 24, 36, 14, 12, "#8fa9c0") for i in range(4)]
    parts += [rect(76, 52, 16, 16, "#6d4c41"), rect(58, 12, 54, 14, "#fff", 'stroke="#c62828" stroke-width="1.5"'),
              label(85, 23, "CLINIC", 10, "#c62828"),
              path("M126 26l8 10-6 2 8 10", "none", NAVY, 2),
              quad(160, 14, 14, NAVY),
              path("M156 22L138 30", "none", "#ff7043", 2, 'stroke-dasharray="3 2"')]
    return canvas(200, 80, parts)


def oil_ruling():
    parts = [rect(0, 0, 200, 80, "#cfdde8"), rect(0, 48, 200, 32, "#2f6690"),
             path("M0 58h200M0 70h200", "none", "#5b8fb9", 2, 'stroke-dasharray="12 9"'),
             path("M40 48l6-32h8l6 32", "none", "#37474f", 3),
             path("M44 30h16M42 40h20", "none", "#37474f", 2),
             rect(26, 46, 52, 7, "#455a64"), rect(32, 53, 5, 16, "#455a64"), rect(67, 53, 5, 16, "#455a64"),
             path("M54 14l4-6 3 6", "#ff7043"),
             '<g transform="rotate(-24 140 26)">' + rect(118, 14, 40, 16, "#6d4423", 'rx="3"')
             + rect(135, 30, 5, 34, "#7b4d28") + "</g>",
             rect(108, 44, 52, 7, "#5d3a1f", 'rx="2"')]
    return canvas(200, 80, parts)


def cup_final():
    parts = [rect(0, 0, 200, 80, "#388e3c")]
    parts += [rect(i * 25, 0, 12.5, 80, "#2e7d32") for i in range(8)]
    parts += [path("M0 50h200M100 0v80", "none", "#e8f5e9", 1.5, 'opacity=".7"'),
              dot(100, 50, 14, "none", 'stroke="#e8f5e9" stroke-width="1.5" opacity=".7"'),
              path("M30 14h36v10a18 18 0 0 1-36 0z", "#ffd54f", "#c49000", 2),
              path("M30 18h-8a8 8 0 0 0 8 10M66 18h8a8 8 0 0 1-8 10", "none", "#c49000", 2.5),
              rect(44, 40, 8, 12, "#c49000"), rect(36, 52, 24, 8, "#8d6e63"),
              rect(120, 14, 64, 34, NAVY, 'rx="4"'), label(152, 40, "1-0", 24, "#ffd54f")]
    return canvas(200, 80, parts)


def la_quake():
    trace = []
    for i in range(80):
        swing = 30 * math.exp(-((i - 30) / 9) ** 2) + 3
        trace.append(f"{6 + i * 2.4:.1f},{30 + swing * 0.8 * math.sin(i * 1.7) * (1 if i % 2 else -1):.1f}")
    parts = [rect(0, 0, 200, 80, "#fff8ee"), path("M0 10h200M0 30h200M0 50h200", "none", "#f0d9c6", 1),
             f'<polyline points="{" ".join(trace)}" fill="none" stroke="#c62828" stroke-width="1.8"/>']
    parts += towers(76, "#90a4ae", right=130, tallest=18, seed=2)
    parts.append(rect(0, 74, 200, 6, "#e0c9a6"))
    for x in (150, 178):
        parts += [path(f"M{x} 74v-18", "none", "#6d4c41", 2),
                  path(f"M{x} 56l-8 2M{x} 56l8 2M{x} 56l-6-5M{x} 56l6-5", "none", "#2e7d32", 2)]
    return canvas(200, 80, parts)


def shopping():
    parts = [rect(0, 0, 200, 80, "#fde9e4"), rect(20, 12, 100, 62, "#fff", 'rx="4" stroke="#b0bec5" stroke-width="2"'),
             rect(20, 12, 100, 12, "#cfd8dc", 'rx="4"'), dot(28, 18, 2, "#e53935"), dot(35, 18, 2, "#fbc02d"),
             rect(30, 32, 34, 26, "#ffcc80"), rect(70, 32, 40, 6, "#90a4ae"), rect(70, 42, 30, 6, "#90a4ae"),
             rect(70, 54, 40, 12, "#b42318", 'rx="2"'), label(90, 63.5, "BUY", 9, "#fff"),
             path("M134 26h10l8 30h30l6-22h-40", "none", NAVY, 3, 'stroke-linejoin="round"'),
             dot(156, 64, 4, NAVY), dot(176, 64, 4, NAVY),
             rect(150, 30, 10, 14, "#e53935"), rect(162, 34, 12, 10, "#1e88e5")]
    return canvas(200, 80, parts)


def street_clash():
    """Protesters face a riot line; a water cannon arcs over a smoky street."""
    parts = [rect(0, 0, 200, 80, "#e9e4da"), rect(0, 62, 200, 18, "#9e9e9e"),
             rect(118, 14, 76, 48, "#d7c9ae"), rect(118, 10, 76, 6, "#b8a47f")]
    parts += [rect(126 + i * 17, 24, 9, 12, "#7a8a9a") for i in range(4)]
    parts += smoke(96, 52, 4, grey="#9aa0a6", step=(6, -8), grow=3, start=7)
    for i in range(6):  # protesters, left
        x = 10 + i * 13
        parts += [dot(x, 44, 4.5, "#5d4037"), rect(x - 5, 49, 10, 14, "#c62828" if i % 2 else "#1565c0", 'rx="3"')]
    parts.append(rect(16, 26, 26, 14, "#fff", 'stroke="#555"'))
    parts.append(path("M29 40v8", "none", "#555", 1.5))
    for i in range(4):  # riot police, right, with shields
        x = 132 + i * 15
        parts += [dot(x, 44, 4.5, NAVY), rect(x - 6, 48, 12, 15, "#263238", 'rx="2"')]
    parts.append(path("M186 30Q150 6 100 38", "none", "#64b5f6", 3, 'stroke-dasharray="5 3"'))
    parts.append(rect(180, 26, 16, 12, "#37474f", 'rx="2"'))
    return canvas(200, 80, parts)


def sea_rescue():
    parts = [rect(0, 0, 200, 80, "#e8f1f8"), rect(0, 52, 200, 28, "#1f5f8b"),
             path("M0 62h200M0 72h200", "none", "#4f8fc0", 2, 'stroke-dasharray="10 8"'),
             path("M150 44l26-26h6v30z", "#e0c9a6"), path("M34 48h90l-8 12H40z", "#90a4ae")]
    parts += [dot(44 + i * 9, 44, 3.6, "#6d4c41") for i in range(8)]
    parts += [rect(40, 46, 76, 4, "#ff9800"), path("M138 56h52l-6 8h-42z", "#eceff1", "#90a4ae", 1),
              rect(156, 48, 16, 8, "#1565c0")]
    return canvas(200, 80, parts)


def orbit_handover():
    parts = [rect(0, 0, 200, 80, "#0b1633")]
    parts += [dot((i * 47) % 200, (i * 31) % 80, 0.8, "#fff") for i in range(30)]
    parts += [path("M0 80Q100 56 200 80z", "#2e6fb5"), rect(78, 34, 44, 10, "#eceff1", 'rx="4"'),
              rect(95, 18, 10, 44, "#cfd8dc", 'rx="4"'),
              path("M78 39H65M122 39h13M65 26v26M135 26v26", "none", "#b0bec5", 2)]
    parts += [rect(x, y, 26, 12, "#1e4fa3", 'stroke="#90caf9" stroke-width=".8"')
              for x, y in [(52, 20), (52, 46), (122, 20), (122, 46)]]
    return canvas(200, 80, parts)


PICTURES = {
    "taiwan_vote": taiwan_vote, "school_blast": school_blast, "drone_night": drone_night,
    "victoria_vote": victoria_vote, "pm_rotation": pm_rotation, "wedding_strike": wedding_strike,
    "gaza_clinic": gaza_clinic, "oil_ruling": oil_ruling, "cup_final": cup_final, "la_quake": la_quake,
    "shopping": shopping, "street_clash": street_clash, "sea_rescue": sea_rescue, "orbit_handover": orbit_handover,
}

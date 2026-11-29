"""A small world outline for the locator map, from Natural Earth's 1:110m land."""
import json
import math
import os
from pathlib import Path

WEST, EAST, SOUTH, NORTH = -168.0, 190.0, -56.0, 76.0


def _stretch(lat):
    # Gentle Miller-like stretch: keeps Europe readable without a huge Arctic.
    return 1.25 * math.log(math.tan(math.pi / 4 + 0.4 * math.radians(lat)))


def place_on(lon, lat, width, height):
    if lon < WEST:
        lon += 360
    x = (lon - WEST) / (EAST - WEST) * width
    y = (_stretch(NORTH) - _stretch(lat)) / (_stretch(NORTH) - _stretch(SOUTH)) * height
    return x, y


def coastline(width, height):
    folder = os.environ.get("NE_DIR")
    if not folder:
        raise SystemExit("NE_DIR must name the folder with ne_110m_land.geojson")
    land = json.loads(Path(folder, "ne_110m_land.geojson").read_text(encoding="utf-8"))
    shapes = []
    for feature in land["features"]:
        geometry = feature["geometry"]
        rings = ([geometry["coordinates"][0]] if geometry["type"] == "Polygon"
                 else [poly[0] for poly in geometry["coordinates"]])
        for ring in rings:
            kept, previous = [], None
            for lon, lat in ring:
                if lat < -58:
                    continue
                x, y = place_on(lon, lat, width, height)
                if previous and abs(x - previous[0]) + abs(y - previous[1]) <= 0.8:
                    continue
                kept.append(f"{x:.1f},{y:.1f}")
                previous = (x, y)
            if len(kept) >= 3:
                shapes.append("M" + " L".join(kept) + "Z")
    return " ".join(shapes)

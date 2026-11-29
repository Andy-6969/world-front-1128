"""Turn Chrome's 2x screenshot into the 1024 px entry plus two preview sizes."""
import sys
from pathlib import Path

from PIL import Image

LIMIT = 1024 * 1024


def main(shot, target):
    with Image.open(shot) as raw:
        page = raw.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
    page.save(target, optimize=True)
    if target.stat().st_size > LIMIT:  # fall back to a 256-colour palette to stay under 1 MiB
        page.quantize(colors=256, dither=Image.Dither.NONE).save(target, optimize=True)
    for side in (300, 480):
        page.resize((side, side), Image.Resampling.LANCZOS).save(shot.with_name(f"preview{side}.png"))
    print(f"{target.name}: {target.stat().st_size:,} bytes")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

"""Turn a flat, saturated key-colour background into real alpha. Requires Pillow.

For image tools without a transparent-background option: generate the icon on one flat
colour that the icon doesn't use, then run this. It writes a new file, changes only the
background and the pixels blended with it, and refuses white, grey or black backgrounds and
ones that are uneven along the image's edge. Look at the result: patches of another shade
further in are kept, because they could be part of the symbol.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageFilter
except ImportError:
    raise SystemExit("Pillow is required: python -m pip install Pillow")

SATURATION = 180 # weaker key colours are too close to white, grey or black
BACKGROUND = 60  # colour distance still counted as the key colour
REACH = 2        # pixels around the background that may be blended with it
BLEND = 30       # how closely a blended pixel must match a mix of the key and a symbol colour


def distance(a: tuple, b: tuple) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def unblend(pixel: tuple, key: tuple, near: list) -> tuple:
    """Split an edge pixel into a symbol colour and alpha, or keep it solid if it is not a blend."""
    best, best_alpha, best_span = pixel, 1.0, distance(pixel, key)
    for colour in near:
        span = distance(colour, key)
        if span <= best_span:
            continue
        share = sum((p - k) * (c - k) for p, k, c in zip(pixel, key, colour)) / span ** 2
        mix = [k + share * (c - k) for k, c in zip(key, colour)]
        if 0 <= share <= 1 and distance(pixel, mix) < BLEND:
            best, best_alpha, best_span = colour, share, span
    if best_alpha > 0.95:
        return (*pixel, 255)  # too little key colour to see; keep the original exactly
    return (*best, round(255 * best_alpha))


def remove_key(source: Path, target: Path) -> dict:
    with Image.open(source) as opened:
        image = opened.convert("RGB")
    width, height = image.size
    pixels = image.load()
    border = [pixels[x, y] for x in range(width) for y in (0, height - 1)]
    border += [pixels[x, y] for y in range(height) for x in (0, width - 1)]
    key = tuple(sorted(channel)[len(border) // 2] for channel in zip(*border))
    result = {"path": str(target), "key_colour": "#%02X%02X%02X" % key, "status": "FAIL"}
    if max(key) - min(key) < SATURATION:
        return {**result, "reason": "The background is not a saturated key colour. Regenerate on flat #00FF00 or #FF00FF."}
    if sum(distance(pixel, key) < BACKGROUND for pixel in border) < 0.95 * len(border):
        return {**result, "reason": "The background is uneven or the symbol touches the edge. Regenerate it."}

    # Largest channel difference is a cheap whole-image test; the exact distance is used at the edges.
    channels = ImageChops.difference(image, Image.new("RGB", image.size, key)).split()
    difference = ImageChops.lighter(ImageChops.lighter(*channels[:2]), channels[2])
    background = difference.point(lambda value: 255 if value < BACKGROUND else 0)
    edge = ImageChops.subtract(background.filter(ImageFilter.MaxFilter(REACH * 2 + 1)), background)
    output = image.convert("RGBA")
    output.putalpha(ImageChops.invert(background))
    out = output.load()
    edge_data = edge.tobytes()
    for index, flag in enumerate(edge_data):
        if not flag:
            continue
        x, y = index % width, index // width
        near = [pixels[i, j] for i in range(max(0, x - REACH), min(width, x + REACH + 1))
                for j in range(max(0, y - REACH), min(height, y + REACH + 1))]
        out[x, y] = unblend(pixels[x, y], key, near)
    for index, flag in enumerate(background.tobytes()):
        if flag:
            out[index % width, index // width] = (0, 0, 0, 0)
    target.parent.mkdir(parents=True, exist_ok=True)
    if output.getchannel("A").getextrema()[1] == 0:
        return {**result, "reason": "There is no symbol, only the key colour. Regenerate it."}
    with open(target, "xb") as file:
        output.save(file, "PNG")
    return {**result, "status": "KEY_REMOVED_VISUAL_REVIEW_REQUIRED", "size": [width, height]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path, help="new PNG file; must not exist yet")
    args = parser.parse_args()
    if args.target.suffix.lower() != ".png":
        parser.error("the target must be a .png file")
    if args.target.exists():
        parser.error(f"{args.target} already exists")
    try:
        result = remove_key(args.source, args.target)
    except (OSError, ValueError) as error:
        result = {"path": str(args.source), "status": "FAIL", "reason": str(error)}
    text = json.dumps(result, ensure_ascii=False, indent=2)
    try:
        text.encode(sys.stdout.encoding or "utf-8")
    except UnicodeEncodeError:  # for example a cp950 console and a file name it can't show
        text = json.dumps(result, indent=2)
    print(text)
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

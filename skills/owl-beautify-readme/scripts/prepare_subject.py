#!/usr/bin/env python3
"""Prepare a PNG subject, optionally removing a flat color key."""
import argparse
from pathlib import Path
import tempfile
from PIL import Image, ImageColor


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--key", help="Background color such as #00ff00")
    parser.add_argument("--tolerance", type=int, default=24)
    args = parser.parse_args()
    if not 0 <= args.tolerance <= 255:
        parser.error("tolerance must be between 0 and 255")
    try:
        if args.output.resolve() == args.input.resolve() or (
            args.output.exists() and args.input.exists() and args.output.samefile(args.input)
        ):
            raise ValueError("output must not refer to the input file")
        with Image.open(args.input) as source:
            image = source.convert("RGBA")
        if args.key:
            key = ImageColor.getrgb(args.key)
            if len(key) != 3:
                raise ValueError("color must be RGB")
            pixels = []
            for red, green, blue, alpha in image.getdata():
                if max(abs(red-key[0]), abs(green-key[1]), abs(blue-key[2])) <= args.tolerance:
                    alpha = 0
                pixels.append((red, green, blue, alpha))
            image.putdata(pixels)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=args.output.parent, suffix=".png", delete=False) as temp:
            temporary = Path(temp.name)
        try:
            image.save(temporary, format="PNG")
            temporary.replace(args.output)
        finally:
            temporary.unlink(missing_ok=True)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Subject preparation failed: {exc}\n")


if __name__ == "__main__":
    main()

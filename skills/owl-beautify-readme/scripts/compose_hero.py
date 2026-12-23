#!/usr/bin/env python3
"""Fill the hero-subject SVG image slot and export PNG or WebP."""
import argparse
import base64
import io
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from PIL import Image


def same_file(left, right):
    if left.resolve() == right.resolve():
        return True
    return left.exists() and right.exists() and left.samefile(right)


def png_data(image):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layout", type=Path)
    parser.add_argument("subject", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() not in {".png", ".webp"}:
        parser.error("output must end in .png or .webp")
    renderer = shutil.which("rsvg-convert")
    if not renderer:
        parser.exit(1, "rsvg-convert is required\n")
    try:
        if any(same_file(args.output, source) for source in (args.layout, args.subject)):
            raise ValueError("output must not refer to an input file")
        root = ET.parse(args.layout).getroot()
        matches = [node for node in root.iter() if node.get("id") == "hero-subject"]
        if len(matches) != 1 or matches[0].tag.rsplit("}", 1)[-1] != "image":
            raise ValueError("layout must have exactly one image with id hero-subject")

        xlink_href = "{http://www.w3.org/1999/xlink}href"
        for node in root.iter():
            if node.tag.rsplit("}", 1)[-1] != "image" or node is matches[0]:
                continue
            href = node.get("href") or node.get(xlink_href)
            if not href:
                raise ValueError("an image in the layout has no href")
            if href.startswith("data:"):
                header, separator, encoded = href.partition(",")
                if not separator or header.lower() not in {
                    "data:image/png;base64", "data:image/jpeg;base64",
                    "data:image/webp;base64", "data:image/gif;base64",
                }:
                    raise ValueError("unsupported embedded image reference")
                with Image.open(io.BytesIO(base64.b64decode(encoded, validate=True))) as image:
                    image.load()
                    embedded = png_data(image)
                node.attrib.pop(xlink_href, None)
                node.set("href", embedded)
                continue
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or parts.query or parts.fragment:
                raise ValueError(f"unsupported image reference: {href}")
            source = (args.layout.resolve().parent / unquote(parts.path)).resolve()
            if same_file(args.output, source):
                raise ValueError("output must not refer to an input image")
            with Image.open(source) as image:
                image.load()
                embedded = png_data(image)
            node.attrib.pop(xlink_href, None)
            node.set("href", embedded)

        with Image.open(args.subject) as image:
            image.load()
            embedded = png_data(image)
        matches[0].attrib.pop(xlink_href, None)
        matches[0].set("href", embedded)
        with tempfile.TemporaryDirectory() as directory:
            svg = Path(directory) / "layout.svg"
            png = Path(directory) / "hero.png"
            ET.ElementTree(root).write(svg, encoding="utf-8", xml_declaration=True)
            subprocess.run([renderer, str(svg), "-o", str(png)], check=True, capture_output=True)
            with Image.open(png) as rendered:
                rendered.load()
                args.output.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=args.output.parent, suffix=args.output.suffix, delete=False) as temp:
                    temporary = Path(temp.name)
                try:
                    rendered.save(temporary, format="PNG" if args.output.suffix.lower() == ".png" else "WEBP")
                    temporary.replace(args.output)
                finally:
                    temporary.unlink(missing_ok=True)
    except (OSError, ValueError, ET.ParseError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Composition failed: {exc}\n")


if __name__ == "__main__":
    main()

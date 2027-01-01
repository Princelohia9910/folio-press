#!/usr/bin/env python3
"""Compile ordered 4:5 carousel slide PNGs into a LinkedIn-ready multi-page PDF.

Example:
  python3 scripts/compile_pdf.py --slides-dir decks/01-ai-message-pipeline/slides --out decks/01-ai-message-pipeline/deck.pdf
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

from PIL import Image


def natural_slide_key(path: Path) -> Tuple[int, str]:
    match = re.search(r"(\d+)", path.stem)
    return (int(match.group(1)) if match else 999999, path.name)


def collect_slides(slides_dir: Path) -> List[Path]:
    if not slides_dir.is_dir():
        raise FileNotFoundError(f"Slides directory does not exist: {slides_dir}")

    pngs = sorted(
        (p for p in slides_dir.iterdir() if p.is_file() and p.suffix.lower() == ".png"),
        key=natural_slide_key,
    )
    if not pngs:
        raise ValueError(f"No PNG slides found in: {slides_dir}")
    return pngs


def to_rgb(image: Image.Image) -> Image.Image:
    if image.mode == "RGB":
        return image.copy()
    if image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info):
        rgba = image.convert("RGBA")
        background = Image.new("RGB", rgba.size, (255, 255, 255))
        background.paste(rgba, mask=rgba.split()[3])
        return background
    return image.convert("RGB")


def compile_pdf(slides_dir: Path, out_pdf: Path, resolution: float = 150.0) -> Tuple[int, Tuple[int, int], int]:
    slide_paths = collect_slides(slides_dir)
    rgb_pages: List[Image.Image] = []
    first_size: Tuple[int, int] = (0, 0)

    for idx, slide_path in enumerate(slide_paths, start=1):
        with Image.open(slide_path) as im:
            w, h = im.size
            ratio = w / h if h else 0.0
            if abs(ratio - 0.8) > 0.01:
                print(
                    f"WARNING: Slide {idx} ({slide_path.name}) is {w}x{h} (ratio {ratio:.3f}, expected 0.800 / 4:5).",
                    file=sys.stderr,
                )
            if idx == 1:
                first_size = (w, h)
            rgb_pages.append(to_rgb(im))

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    head, tail = rgb_pages[0], rgb_pages[1:]
    head.save(
        out_pdf,
        format="PDF",
        resolution=resolution,
        save_all=True,
        append_images=tail,
    )
    for page in rgb_pages:
        page.close()

    size_bytes = out_pdf.stat().st_size
    return len(slide_paths), first_size, size_bytes


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compile ordered 4:5 slide PNGs into a LinkedIn multi-page PDF.")
    parser.add_argument("--slides-dir", type=Path, required=True, help="Directory containing ordered PNG slides.")
    parser.add_argument("--out", type=Path, required=True, help="Output PDF file path.")
    parser.add_argument("--resolution", type=float, default=150.0, help="PDF DPI metadata (default: 150.0).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    pages, first_size, size_bytes = compile_pdf(
        args.slides_dir.resolve(),
        args.out.resolve(),
        resolution=args.resolution,
    )
    size_mb = size_bytes / (1024 * 1024)
    print(
        f"COMPILED PDF: {args.out.resolve()} | pages={pages} | "
        f"slide_dims={first_size[0]}x{first_size[1]} | dpi={args.resolution} | size={size_mb:.2f} MB"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

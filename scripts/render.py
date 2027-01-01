#!/usr/bin/env python3
"""Headless Chromium renderer for Editorial Carousel Studio slides.

Renders 1080x1350 (4:5) slides at device_scale_factor=2 -> crisp 2160x2700 PNGs.

Examples:
  python3 scripts/render.py --deck decks/01-ai-message-pipeline/deck.json --slide 1 --out proof/deck01-slide01-proof.png
  python3 scripts/render.py --deck decks/01-ai-message-pipeline/deck.json
  python3 scripts/render.py --proof-json /tmp/proof-s1.json --out proof/deck01-slide01-proof.png
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image
from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = PROJECT_ROOT / "templates" / "slide.html"
VIEWPORT_W = 1080
VIEWPORT_H = 1350
EXPECTED_FONT_FAMILIES = ("Newsreader", "Inter", "JetBrains Mono")


def resolve_image_uri(image_path: Optional[str], base_dir: Path) -> str:
    if not image_path:
        raise ValueError("Slide is missing required imagePath.")

    if image_path.startswith(("http://", "https://", "data:", "file://")):
        return image_path

    candidate = Path(image_path)
    search_paths: List[Path] = []
    if candidate.is_absolute():
        search_paths.append(candidate)
    else:
        search_paths.append((base_dir / candidate).resolve())
        search_paths.append((PROJECT_ROOT / candidate).resolve())

    for p in search_paths:
        if p.is_file():
            return p.as_uri()

    tried = ", ".join(str(p) for p in search_paths)
    raise FileNotFoundError(f"Could not locate slide artwork '{image_path}'. Tried: {tried}")


def build_payload(deck: Dict[str, Any], slide: Dict[str, Any], base_dir: Path) -> Dict[str, Any]:
    slide_copy = dict(slide)
    slide_copy["resolvedImageSrc"] = resolve_image_uri(slide.get("imagePath"), base_dir)
    return {
        "slug": deck.get("slug", ""),
        "deckNumber": deck.get("deckNumber", "01"),
        "category": deck.get("category", "TECHNOLOGY EXPLAINED"),
        "accent": deck.get("accent", "#2454FF"),
        "issueLabel": deck.get("issueLabel", "ISSUE 01"),
        "title": deck.get("title", ""),
        "slide": slide_copy,
    }


def render_single(
    page: Any,
    payload: Dict[str, Any],
    out_path: Path,
    scale: int,
) -> Tuple[List[str], Dict[str, Any], Tuple[int, int]]:
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Set payload before scripts run in template HTML
    serialized = json.dumps(payload, ensure_ascii=False)
    page.add_init_script(script=f"window.__SLIDE_DATA__ = {serialized};")

    page.goto(TEMPLATE_PATH.as_uri(), wait_until="networkidle", timeout=60000)

    # Ensure DOM rendered
    page.wait_for_selector('#slide-root[data-rendered="true"]', timeout=15000)

    # Wait for Google Fonts to finish loading
    page.evaluate("() => document.fonts.ready")

    # Wait for all images to decode with naturalWidth > 0
    img_report = page.evaluate(
        """async () => {
            const imgs = Array.from(document.querySelectorAll('img'));
            const results = await Promise.all(imgs.map(img => new Promise(resolve => {
                if (img.complete) {
                    resolve({ src: img.src, naturalWidth: img.naturalWidth, naturalHeight: img.naturalHeight });
                    return;
                }
                const done = () => resolve({ src: img.src, naturalWidth: img.naturalWidth, naturalHeight: img.naturalHeight });
                img.addEventListener('load', done, { once: true });
                img.addEventListener('error', done, { once: true });
            })));
            return results;
        }"""
    )
    for item in img_report:
        if int(item.get("naturalWidth", 0)) <= 0:
            raise RuntimeError(f"Image failed to load (naturalWidth=0): {item.get('src')}")

    # Double rAF for clean font/filter compositing
    page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")

    font_details = page.evaluate(
        """() => {
            const loaded = [];
            for (const f of document.fonts) {
                if (f.status === 'loaded') {
                    loaded.push({ family: f.family.replace(/['"]/g, ''), weight: f.weight, style: f.style });
                }
            }
            return loaded;
        }"""
    )
    unique_families = sorted({entry["family"] for entry in font_details})

    overflow_metrics = page.evaluate(
        """() => {
            const root = document.getElementById('slide-root');
            return {
                scrollWidth: root.scrollWidth,
                scrollHeight: root.scrollHeight,
                clientWidth: root.clientWidth,
                clientHeight: root.clientHeight,
            };
        }"""
    )

    page.screenshot(
        path=str(out_path),
        full_page=False,
        clip={"x": 0, "y": 0, "width": VIEWPORT_W, "height": VIEWPORT_H},
        type="png",
    )

    with Image.open(out_path) as im:
        dims = im.size

    expected_dims = (VIEWPORT_W * scale, VIEWPORT_H * scale)
    if dims != expected_dims:
        raise RuntimeError(f"Unexpected output dimensions {dims}; expected {expected_dims}.")

    return unique_families, overflow_metrics, dims


def load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render Editorial Carousel Studio slides to 2160x2700 PNG.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--deck", type=Path, help="Path to a deck.json file.")
    group.add_argument("--proof-json", type=Path, help="Path to a standalone proof JSON file.")
    parser.add_argument("--slide", type=int, help="1-indexed slide number to render (default: all slides).")
    parser.add_argument("--out", type=Path, help="Output PNG path (single slide) or output directory (full deck).")
    parser.add_argument("--scale", type=int, default=2, help="device_scale_factor (default: 2 -> 2160x2700).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if not TEMPLATE_PATH.is_file():
        print(f"ERROR: Missing template {TEMPLATE_PATH}", file=sys.stderr)
        return 1

    jobs: List[Tuple[Dict[str, Any], Path]] = []

    if args.proof_json:
        proof_path = args.proof_json.resolve()
        data = load_json(proof_path)
        if "slide" in data and isinstance(data["slide"], dict):
            slide_obj = data["slide"]
            deck_obj = {k: v for k, v in data.items() if k != "slide"}
        elif "slides" in data and isinstance(data["slides"], list) and data["slides"]:
            target = args.slide or 1
            slide_obj = next((s for s in data["slides"] if int(s.get("index", 0)) == target), data["slides"][0])
            deck_obj = data
        else:
            raise ValueError("--proof-json must contain either a 'slide' object or non-empty 'slides' array.")

        out_path = (args.out or (PROJECT_ROOT / "proof" / "slide-proof.png")).resolve()
        jobs.append((build_payload(deck_obj, slide_obj, proof_path.parent), out_path))
    else:
        deck_path = args.deck.resolve()
        deck = load_json(deck_path)
        slides = deck.get("slides", [])
        if not slides:
            raise ValueError(f"Deck {deck_path} has no slides.")

        if args.slide is not None:
            match = next((s for s in slides if int(s.get("index", 0)) == args.slide), None)
            if match is None:
                raise ValueError(f"Slide {args.slide} not found in {deck_path}.")
            out_path = (args.out or (deck_path.parent / "slides" / f"{args.slide:02d}.png")).resolve()
            jobs.append((build_payload(deck, match, deck_path.parent), out_path))
        else:
            out_dir = (args.out or (deck_path.parent / "slides")).resolve()
            for slide in sorted(slides, key=lambda s: int(s.get("index", 0))):
                idx = int(slide.get("index", 0))
                jobs.append((build_payload(deck, slide, deck_path.parent), out_dir / f"{idx:02d}.png"))

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for payload, out_path in jobs:
                context = browser.new_context(
                    viewport={"width": VIEWPORT_W, "height": VIEWPORT_H},
                    device_scale_factor=args.scale,
                )
                page = context.new_page()
                try:
                    loaded_families, overflow, dims = render_single(page, payload, out_path, args.scale)
                finally:
                    context.close()

                missing_fonts = [f for f in EXPECTED_FONT_FAMILIES if f not in loaded_families]
                overflow_flag = (
                    overflow["scrollWidth"] > VIEWPORT_W or overflow["scrollHeight"] > VIEWPORT_H
                )
                print(
                    f"RENDERED: {out_path} | dims={dims[0]}x{dims[1]} | "
                    f"loaded_fonts={loaded_families} | "
                    f"overflow={overflow_flag} ({overflow['scrollWidth']}x{overflow['scrollHeight']})"
                )
                if missing_fonts:
                    print(f"WARNING: Expected Google Fonts did not load: {missing_fonts}", file=sys.stderr)
                if overflow_flag:
                    print(f"WARNING: Canvas overflow detected on {out_path}: {overflow}", file=sys.stderr)
        finally:
            browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

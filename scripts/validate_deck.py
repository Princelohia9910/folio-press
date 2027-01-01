#!/usr/bin/env python3
"""Validate FolioPress carousel decks (`deck.json` + `copy.md`) with zero third-party deps."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

EXPECTED_DECK_KEYS = {
    "slug",
    "deckNumber",
    "category",
    "accent",
    "issueLabel",
    "title",
    "slides",
}

EXPECTED_SLIDE_KEYS = {
    "index",
    "total",
    "role",
    "layout",
    "eyebrow",
    "headline",
    "subcopy",
    "cta",
    "captionChips",
    "sourceNote",
    "imagePath",
    "imagePrompt",
}

EXPECTED_LAYOUTS = [
    "cover",
    "plate-top",
    "plate-bottom",
    "plate-top",
    "plate-bottom",
    "plate-top",
    "contrast-twist",
    "takeaway",
]

ALLOWED_CATEGORIES = {
    "TECHNOLOGY EXPLAINED",
    "BUSINESS INTELLIGENCE",
    "CURIOSITY-DRIVEN",
}

MAX_HEADLINE_WORDS = 12
MAX_SUBCOPY_WORDS = 24
MAX_CHIPS = 3
MAX_CHIP_CHARS = 20

NO_TEXT_TERMS = ("zero text", "no text")
PROXY_URL_MARKER = "grounding-api-redirect"


def count_words(text: str) -> int:
    return len([w for w in text.strip().split() if w])


def validate_deck(deck_json_path: Path) -> list[str]:
    errors: list[str] = []
    label = str(deck_json_path.parent.name)

    try:
        data = json.loads(deck_json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"[{label}] Invalid JSON: {exc}"]

    if not isinstance(data, dict):
        return [f"[{label}] Root must be a JSON object"]

    missing_keys = EXPECTED_DECK_KEYS - set(data.keys())
    extra_keys = set(data.keys()) - EXPECTED_DECK_KEYS
    if missing_keys:
        errors.append(f"[{label}] Missing deck keys: {sorted(missing_keys)}")
    if extra_keys:
        errors.append(f"[{label}] Unexpected deck keys: {sorted(extra_keys)}")

    if data.get("slug") != deck_json_path.parent.name:
        errors.append(
            f"[{label}] slug '{data.get('slug')}' does not match directory name"
        )
    if data.get("category") not in ALLOWED_CATEGORIES:
        errors.append(f"[{label}] Invalid category: {data.get('category')!r}")
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(data.get("accent", ""))):
        errors.append(f"[{label}] Invalid hex accent: {data.get('accent')!r}")

    slides = data.get("slides")
    if not isinstance(slides, list) or len(slides) != 8:
        errors.append(f"[{label}] slides must be an array of exactly 8 items")
        return errors

    for pos, slide in enumerate(slides):
        expected_idx = pos + 1
        prefix = f"[{label} slide {expected_idx:02d}]"
        if not isinstance(slide, dict):
            errors.append(f"{prefix} Slide must be an object")
            continue

        s_missing = EXPECTED_SLIDE_KEYS - set(slide.keys())
        s_extra = set(slide.keys()) - EXPECTED_SLIDE_KEYS
        if s_missing:
            errors.append(f"{prefix} Missing keys: {sorted(s_missing)}")
        if s_extra:
            errors.append(f"{prefix} Unexpected keys: {sorted(s_extra)}")

        if slide.get("index") != expected_idx:
            errors.append(f"{prefix} index must be {expected_idx}")
        if slide.get("total") != 8:
            errors.append(f"{prefix} total must be 8")
        if slide.get("layout") != EXPECTED_LAYOUTS[pos]:
            errors.append(
                f"{prefix} layout must be '{EXPECTED_LAYOUTS[pos]}', got '{slide.get('layout')}'"
            )

        headline = str(slide.get("headline", ""))
        subcopy = str(slide.get("subcopy", ""))
        if count_words(headline) > MAX_HEADLINE_WORDS:
            errors.append(
                f"{prefix} headline exceeds {MAX_HEADLINE_WORDS} words ({count_words(headline)}): {headline!r}"
            )
        if count_words(subcopy) > MAX_SUBCOPY_WORDS:
            errors.append(
                f"{prefix} subcopy exceeds {MAX_SUBCOPY_WORDS} words ({count_words(subcopy)}): {subcopy!r}"
            )

        cta = slide.get("cta")
        if expected_idx < 8 and cta is not None:
            errors.append(f"{prefix} cta must be null on slides 1-7")
        if expected_idx == 8 and (not isinstance(cta, str) or not cta.strip()):
            errors.append(f"{prefix} cta must be a non-empty string on slide 8")

        chips = slide.get("captionChips")
        if not isinstance(chips, list) or len(chips) > MAX_CHIPS:
            errors.append(f"{prefix} captionChips must be a list of <= {MAX_CHIPS} tags")
        else:
            for chip in chips:
                if not isinstance(chip, str) or len(chip) > MAX_CHIP_CHARS:
                    errors.append(
                        f"{prefix} chip exceeds {MAX_CHIP_CHARS} chars: {chip!r}"
                    )

        expected_img = f"assets/slide-{expected_idx:02d}.png"
        if slide.get("imagePath") != expected_img:
            errors.append(f"{prefix} imagePath must be '{expected_img}'")

        prompt = str(slide.get("imagePrompt", "")).lower()
        if not any(term in prompt for term in NO_TEXT_TERMS):
            errors.append(f"{prefix} imagePrompt must explicitly forbid text")
        if "watermark" not in prompt:
            errors.append(f"{prefix} imagePrompt must explicitly forbid watermarks")

        if "@" in headline or "@" in subcopy:
            errors.append(f"{prefix} Found '@' handle in slide copy")

    copy_md_path = deck_json_path.parent / "copy.md"
    if not copy_md_path.is_file():
        errors.append(f"[{label}] Missing sibling copy.md")
    else:
        copy_text = copy_md_path.read_text(encoding="utf-8")
        if PROXY_URL_MARKER in copy_text:
            errors.append(
                f"[{label}] copy.md contains temporary '{PROXY_URL_MARKER}' proxy URL(s)"
            )
        lower_copy = copy_text.lower()
        if "linkedin" not in lower_copy:
            errors.append(f"[{label}] copy.md missing LinkedIn caption section")
        if "4-image" not in lower_copy:
            errors.append(f"[{label}] copy.md missing X 4-image post section")
        for n in range(1, 9):
            if f"**{n}/8**" not in copy_text and f"{n}/8" not in copy_text:
                errors.append(f"[{label}] copy.md missing X thread item {n}/8")

    return errors


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    if argv:
        targets = []
        for raw in argv:
            p = Path(raw)
            if p.is_dir():
                targets.append(p / "deck.json")
            else:
                targets.append(p)
    else:
        targets = sorted((repo_root / "decks").glob("*/deck.json"))

    if not targets:
        print("No deck.json files found.", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    print(f"Validating {len(targets)} FolioPress deck(s)...")
    for path in targets:
        errs = validate_deck(path)
        status = "PASS" if not errs else "FAIL"
        print(f"  [{status}] {path.parent.name}")
        all_errors.extend(errs)

    if all_errors:
        print("\nValidation errors:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nAll decks passed schema, copy, prompt, and source-link checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

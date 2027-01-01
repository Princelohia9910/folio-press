---
name: folio-press-engine
description: End-to-end orchestrator for producing editorial-grade 4:5 visual explainer carousels in FolioPress — chaining verified research, anti-slop hooks, text-free 3D editorial art direction, deterministic HTML/CSS Playwright rendering, LinkedIn PDF compilation, and automated QA validation.
---

# FolioPress Engine

Orchestrates the 5-stage FolioPress hybrid pipeline so every carousel reads like a print magazine feature, renders crisp typography at `2160 × 2700`, and ships with verified claims across LinkedIn and X.

## Stage 1 — Research & Source Verification

Load bundled skills: `research`, `search-first`.

- Verify every public company metric, study result, date, and pricing claim against primary sources before writing.
- Never invent parameter counts, percentages, revenues, quotes, or growth rates.
- Record **canonical publisher URLs only** inside `copy.md` under `## Verified Sources` (never temporary redirect or proxy URLs).
- Prefer evergreen structural mechanics when private figures cannot be independently verified.

## Stage 2 — Hooks & Anti-Slop Scripting

Load bundled skills: `copywriting`, `copywriting-hooks`, `antislop-copywriting`, `social`.

Author `decks/<NN>-<slug>/deck.json` (conforming to `schemas/deck.schema.json`) and `decks/<NN>-<slug>/copy.md`:

- Enforce the exact 8-slide narrative cadence:
  1. `cover` — Curiosity-driven hook headline + 1-line setup
  2. `plate-top` — Core concept or shift #1
  3. `plate-bottom` — Mechanism or case #2
  4. `plate-top` — Architecture or proof #3
  5. `plate-bottom` — Economics or leverage #4
  6. `plate-top` — Compounding effect or cost #5
  7. `contrast-twist` — Dark obsidian pattern-interrupt revealing the counterintuitive nuance
  8. `takeaway` — Memorable closing principle + `cta` engagement prompt box (`cta` is `null` on Slides 1–7)
- Word budgets:
  - Headline: `<= 12` words
  - Subcopy: `<= 24` words
  - `captionChips`: `0–3` uppercase mono tags, `<= 20` characters each
- Strip filler, hype adjectives, and vague claims. One sharp insight per slide.
- Produce LinkedIn caption, X 4-image condensed post (referencing `01.png`–`08.png`), and X `1/8–8/8` visual thread in `copy.md`.

## Stage 3 — Text-Free 3D Editorial Art Direction

Load bundled skills: `nano-banana-2`, `baoyu-infographic`, `carousel-post-design`, `frontend-design`.

- Generate visual assets into `decks/<NN>-<slug>/assets/slide-01.png` … `slide-08.png`.
- **Never bake text into raster art.** End every `imagePrompt` with:
  `STRICTLY ZERO text, ZERO letters, ZERO words, ZERO numbers, ZERO symbols, ZERO watermarks.`
- Maintain material continuity across every slide in a deck: matte obsidian, brushed anodized metal/brass, frosted optical glass, archival warm paper accents, and restrained chiaroscuro studio lighting aligned with the deck's `--accent` token (`#2454FF` for `TECHNOLOGY EXPLAINED`, `#C84B31` for `BUSINESS INTELLIGENCE`).
- Inspect generated assets immediately and regenerate if any stray glyph, logo, or keyboard legend appears.

## Stage 4 — Deterministic 4:5 Render & PDF Export

```bash
# Single proof slide
python3 scripts/render.py --deck decks/<NN>-<slug>/deck.json --slide 1 --out proof/<slug>-s1.png

# Full 8-slide deck (outputs 01.png .. 08.png at 2160x2700 RGB)
python3 scripts/render.py --deck decks/<NN>-<slug>/deck.json

# Compile LinkedIn multi-page PDF (4:5, 150 DPI, RGB)
python3 scripts/compile_pdf.py --slides-dir decks/<NN>-<slug>/slides --out decks/<NN>-<slug>/carousel.pdf
```

`render.py` waits for `networkidle`, `document.fonts.ready` (`Newsreader`, `Inter`, `JetBrains Mono`), and image decode completion before screenshotting.

## Stage 5 — Automated & Visual Quality Gate

```bash
make validate
```

Then visually inspect every rendered PNG to confirm:
- Zero clipping, overlap, or cramped wrapping
- Loaded editorial web fonts (no system Times/Arial fallback)
- Crisp mobile-scale contrast and headline legibility
- Zero stray AI text inside illustration plates
- Zero brand/handle leaks in core slide chrome

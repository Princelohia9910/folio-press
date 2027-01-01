<div align="center">

# FolioPress

**Editorial-grade `4:5` visual explainer carousel studio.**  
Text-free 3D art · Deterministic HTML/CSS typography · LinkedIn PDF export · Curated AI agent skills bundle

[![Validate Decks & Assets](https://github.com/Princelohia9910/folio-press/actions/workflows/validate.yml/badge.svg)](https://github.com/Princelohia9910/folio-press/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-121316.svg)](LICENSE)
[![Format: 4:5 @2x](https://img.shields.io/badge/Export-2160%C3%972700%20%402x-2454FF.svg)](docs/DESIGN_SYSTEM.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-C84B31.svg)](pyproject.toml)

<br />

<img src="proof/deck01-slide01-proof.png" width="400" alt="FolioPress Deck 01 Slide 1 Editorial Proof" />

<br />
<sub><em>Deck 01, Slide 01 rendered via Playwright headless Chromium — 2160×2700 RGB PNG, zero baked-in raster text.</em></sub>

</div>

---

## Why FolioPress?

Pure AI image generators produce garbled typography, inconsistent margins, and disposable-looking slides. Pure HTML templates look flat and sterile.

**FolioPress uses a hybrid editorial pipeline:**

1. **Image models do what they do best:** museum-grade, **100% text-free** 3D editorial artwork (`assets/slide-01.png` … `slide-08.png`).
2. **HTML/CSS + Playwright do what they do best:** crisp `Newsreader`, `Inter`, and `JetBrains Mono` typography, hairline editorial grids, subtle SVG paper grain, and exact `2160×2700` `@2x` exports.
3. **A bundled AI agent skills suite** guides research, anti-slop hooks, art direction, and source verification from brief to published LinkedIn PDF and X thread.

```mermaid
flowchart LR
    A["Research & Verification<br/>(canonical URLs only)"] --> B["Hooks & Script<br/>(deck.json + copy.md)"]
    B --> C["Text-Free 3D Art<br/>(assets/slide-01..08.png)"]
    C --> D["Playwright Renderer<br/>(2160×2700 PNG @2x)"]
    D --> E["PDF Compiler<br/>(LinkedIn 4:5 PDF)"]
    B --> F["validate_deck.py<br/>(Schema & CI Gate)"]
```

---

## Quickstart

```bash
# 1. Install dependencies & headless Chromium
make setup

# 2. Validate all decks, prompts, copy, and source URLs
make validate

# 3. Render Deck 01 Slide 1 editorial proof
make proof

# 4. Render a full 8-slide deck (outputs slides/01.png .. 08.png)
make render DECK=decks/01-ai-message-pipeline/deck.json

# 5. Compile a LinkedIn multi-page PDF (4:5, 150 DPI, RGB)
make pdf DECK=decks/01-ai-message-pipeline/deck.json
```

> **Note:** Full `make render` requires all 8 artwork files (`assets/slide-01.png`–`slide-08.png`) for that deck. In v0.1, Deck 01 Slide 01 artwork and the compiled proof PNG are included; Phase 2 generates the remaining 31 plates and 4 LinkedIn PDFs.

---

## Included Decks

All four decks are schema-validated, scripted with mobile-legible headlines (`<= 12` words) and subcopy (`<= 24` words), and paired with LinkedIn captions, X 4-image posts, and X `1/8–8/8` visual threads.

| # | Deck | Category | Accent | Spec & Copy |
|---|---|---|---|---|
| **01** | What actually happens when you send a message to an AI model? | `TECHNOLOGY EXPLAINED` | `#2454FF` | [`deck.json`](decks/01-ai-message-pipeline/deck.json) · [`copy.md`](decks/01-ai-message-pipeline/copy.md) |
| **02** | How an AI agent actually works | `TECHNOLOGY EXPLAINED` | `#2454FF` | [`deck.json`](decks/02-how-ai-agents-work/deck.json) · [`copy.md`](decks/02-how-ai-agents-work/copy.md) |
| **03** | How billion-dollar AI companies actually make money | `BUSINESS INTELLIGENCE` | `#C84B31` | [`deck.json`](decks/03-ai-business-models/deck.json) · [`copy.md`](decks/03-ai-business-models/copy.md) |
| **04** | The companies AI is disrupting | `BUSINESS INTELLIGENCE` | `#C84B31` | [`deck.json`](decks/04-companies-ai-disrupting/deck.json) · [`copy.md`](decks/04-companies-ai-disrupting/copy.md) |

---

## Curated Agent Skills Bundle

FolioPress ships project-scoped agent skills under [`.agents/skills/`](.agents/skills/) (tracked in [`skills-lock.json`](skills-lock.json)) covering the full editorial stack:

| Stage | Skill | Source | Purpose |
|---|---|---|---|
| **Orchestration** | [`folio-press-engine`](.agents/skills/folio-press-engine/SKILL.md) | Built-in | End-to-end 5-stage FolioPress production workflow |
| **Hooks & Copy** | `copywriting` | `coreyhaines31/marketingskills` | Conversion-ready headlines, value framing, and copy frameworks |
| **Hooks & Copy** | `copywriting-hooks` | `samber/cc-skills` | Scroll-stopping hook formulas and anti-patterns |
| **Hooks & Copy** | `antislop-copywriting` | `miqdadbadjuber/anti-slop` | Eliminates AI clichés, filler, and inflated claims |
| **Distribution** | `social` | `coreyhaines31/marketingskills` | Platform-native LinkedIn and X formatting & carousel frameworks |
| **Visual Craft** | `frontend-design` | `anthropics/skills` | High-craft typography, composition, and CSS art direction |
| **Visual Craft** | `carousel-post-design` | `spirit-sh/superpowers` | Multi-slide hierarchy, swipe psychology, and platform specs |
| **Visual Craft** | `baoyu-infographic` | `jimliu/baoyu-skills` | 21 infographic layouts × 22 visual style blueprints |
| **Image Prompts** | `nano-banana-2` | `spirit-sh/superpowers` | Structured prompting for Gemini / Nano Banana image generation |
| **Research** | `research` | `warpdotdev/common-skills` | Systematic primary-source discovery and synthesis |
| **Research** | `search-first` | `affaan-m/ecc` | Verify tools, facts, and references before writing |

---

## Repository Structure

```text
folio-press/
├── .agents/skills/              # Project-scoped agent skills + folio-press-engine
├── .github/workflows/           # CI validation (validate.yml)
├── decks/
│   ├── 01-ai-message-pipeline/  # deck.json, copy.md, assets/slide-01.png
│   ├── 02-how-ai-agents-work/    # deck.json, copy.md
│   ├── 03-ai-business-models/   # deck.json, copy.md
│   └── 04-companies-ai-disrupting/ # deck.json, copy.md
├── docs/DESIGN_SYSTEM.md        # Palette, typography, 5 layout modes, art rules
├── proof/deck01-slide01-proof.png # Verified 2160×2700 @2x cover proof
├── schemas/deck.schema.json     # Draft 2020-12 JSON Schema for decks
├── scripts/
│   ├── render.py                # Playwright headless Chromium 4:5 renderer
│   ├── compile_pdf.py           # Pillow multi-page LinkedIn PDF compiler
│   └── validate_deck.py         # Zero-dependency schema, copy & URL validator
├── templates/
│   ├── design-system.css        # Editorial magazine CSS system (5 layout modes)
│   └── slide.html               # Parameterized 1080×1350 slide template
├── CONTRIBUTING.md
├── Makefile
├── pyproject.toml
├── requirements.txt
└── skills-lock.json
```

---

## Roadmap

- [x] **Phase 1:** Reusable 5-layout HTML/CSS renderer, Playwright `@2x` pipeline, Slide 1 proof, 4 researched & validated decks, curated skills bundle, and GitHub CI
- [ ] **Phase 2:** Generate remaining 31 text-free 3D editorial plates, render all 32 PNGs, and compile 4 LinkedIn-ready PDFs
- [ ] **Phase 3:** Automated contact-sheet generator & X 4-image grid previewer

## License

[MIT](LICENSE) © 2027 princelohia

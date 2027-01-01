# FolioPress Design System

Editorial Infographic + Cinematic 3D Hybrid specification for deterministic `4:5` visual explainer carousels.

## Canvas & Export

| Spec | Value |
|---|---|
| Logical viewport | `1080px × 1350px` (`4:5` portrait) |
| Render scale | `device_scale_factor = 2` |
| PNG export | `2160 × 2700` RGB PNG |
| LinkedIn PDF export | Multi-page RGB PDF at `150 DPI` (`4:5` aspect ratio) |
| Grain overlay | SVG `feTurbulence` fractal noise (`3.6%–4%` opacity) |

## Color Tokens

| Token | Hex | Role |
|---|---|---|
| `--paper` | `#F4F1EA` | Archival editorial paper background (Slides 2–6, 8) |
| `--paper-tint` | `#EAE5D9` | Closing CTA callout surface |
| `--rule` | `#D8D2C5` | Hairline editorial dividers |
| `--obsidian` | `#111215` | Dramatic dark cover & contrast-twist canvas (Slides 1, 7) |
| `--ink-dark` | `#121316` | Primary headline ink on paper |
| `--ink-body` | `#3E4047` | Secondary body copy ink on paper |
| `--ink-muted` | `#6F6B63` | Eyebrow, footer & source metadata on paper |
| `--ink-light` | `#F4F1EA` | Primary headline ink on obsidian |
| `--ink-stone` | `#9B968B` | Muted metadata on obsidian |
| `--accent-tech` | `#2454FF` | Electric Cobalt — `TECHNOLOGY EXPLAINED` decks |
| `--accent-biz` | `#C84B31` | Editorial Vermilion — `BUSINESS INTELLIGENCE` decks |

## Typography

All web fonts load from Google Fonts and `scripts/render.py` blocks on `document.fonts.ready` before capturing screenshots (preventing system fallback).

| Role | Family | Size | Weight / Tracking |
|---|---|---|---|
| Cover Headline | `Newsreader` (fallback `Instrument Serif`, `Georgia`) | `74px` | `400`, `-0.026em`, `line-height: 1.04` |
| Interior Headline | `Newsreader` | `58px–62px` | `400`, `-0.025em`, `line-height: 1.06` |
| Subcopy | `Inter` | `27px–28px` | `400`, `-0.01em`, `line-height: 1.38` |
| Eyebrow / Index / Chips | `JetBrains Mono` | `11px–14px` | `500`, uppercase, `0.12em–0.14em` |

## 8-Slide Rhythm (5 Layout Modes)

| Slide | Layout | Surface | Editorial Purpose |
|---|---|---|---|
| `01` | `cover` | Obsidian | Curiosity-driven hook with full-bleed feathered 3D artwork |
| `02, 04, 06` | `plate-top` | Paper | Framed 3D illustration plate on top, editorial claim below |
| `03, 05` | `plate-bottom` | Paper | Headline and insight on top, framed 3D plate and stacked meta below |
| `07` | `contrast-twist` | Obsidian | Visual pattern-interrupt for the counterintuitive surprise |
| `08` | `takeaway` | Paper | Closing synthesis + left-accented CTA / discussion box |

## Persistent Chrome

- **Top bar (`92px`):** Category dot + label (left) · `NN / 08` counter + 8-segment hairline progress rail (right)
- **Bottom bar (`82px`):** Deck `issueLabel` (left) · `SWIPE →` or closing cue (right)
- **No brand names or `@handles`** are hardcoded into the template chrome.

## Text-Free 3D Artwork Standard

Every `imagePrompt` in `deck.json` must specify:
- Tactile museum-grade materials (matte obsidian, brushed anodized metal/brass, frosted optical glass, archival warm paper)
- Dramatic chiaroscuro / studio lighting echoing the deck's `--accent` hue
- Clean negative space where headlines or scrims meet the plate
- Explicit closing constraint: `STRICTLY ZERO text, ZERO letters, ZERO words, ZERO numbers, ZERO symbols, ZERO watermarks.`

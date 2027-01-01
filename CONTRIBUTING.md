# Contributing to FolioPress

Thank you for helping improve FolioPress. Every deck in this repository follows strict editorial, visual, and factual standards.

## Non-Negotiable Rules

1. **Zero invented facts.** Never fabricate parameter counts, revenues, percentages, dates, quotes, or study results. Every public metric cited in `deck.json` or `copy.md` must link to a canonical publisher URL (no temporary redirect or proxy URLs).
2. **Text-free 3D artwork only.** Image generation models introduce garbled glyphs. Generate pure, text-free sculptural/editorial imagery and let HTML/CSS render all typography crisply at `2160 × 2700`.
3. **One insight per slide.** Keep headlines `<= 12` words, subcopy `<= 24` words, and `captionChips` `<= 3` short uppercase mono tags (`<= 20` characters each).
4. **Minimal metadata.** Do not bake personal handles or watermarks into the core slide chrome.

## Adding a New Deck

1. Create `decks/<NN>-<slug>/deck.json` and `decks/<NN>-<slug>/copy.md` matching [`schemas/deck.schema.json`](schemas/deck.schema.json).
2. Follow the exact 8-slide narrative cadence:
   - Slide 1: `cover`
   - Slides 2, 4, 6: `plate-top`
   - Slides 3, 5: `plate-bottom`
   - Slide 7: `contrast-twist`
   - Slide 8: `takeaway` (`cta` required on Slide 8, `null` on Slides 1–7)
3. Run the automated quality gate:
   ```bash
   make validate
   ```
4. Generate text-free artwork into `decks/<NN>-<slug>/assets/slide-01.png` … `slide-08.png`.
5. Render slides and compile the LinkedIn PDF:
   ```bash
   make render DECK=decks/<NN>-<slug>/deck.json
   make pdf DECK=decks/<NN>-<slug>/deck.json
   ```
6. Visually inspect every rendered PNG before opening a pull request.

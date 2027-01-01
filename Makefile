PYTHON ?= python3
DECK ?= decks/01-ai-message-pipeline/deck.json

.PHONY: setup validate proof render pdf check

setup:
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m playwright install chromium

validate:
	$(PYTHON) -m py_compile scripts/render.py scripts/compile_pdf.py scripts/validate_deck.py
	$(PYTHON) scripts/validate_deck.py

proof:
	$(PYTHON) scripts/render.py --deck decks/01-ai-message-pipeline/deck.json --slide 1 --out proof/deck01-slide01-proof.png

render:
	$(PYTHON) scripts/render.py --deck $(DECK)

pdf:
	$(PYTHON) scripts/compile_pdf.py --slides-dir $(dir $(DECK))slides --out $(dir $(DECK))carousel.pdf

check: validate
	$(PYTHON) -c "from PIL import Image; im = Image.open('proof/deck01-slide01-proof.png'); assert im.size == (2160, 2700) and im.mode == 'RGB', im; print('proof OK:', im.size, im.mode)"

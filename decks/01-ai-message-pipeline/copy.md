# Deck 01 — What Actually Happens When You Send a Message to an AI Model?

---

## 1. LinkedIn Document Carousel Caption

Every reply feels like a conversation. Underneath, it is a prediction engine running one step at a time.

When you press send on a prompt, the model does not read your sentence the way a person does—and understanding the actual mechanical pipeline changes how you work with it.

Inside this 8-slide visual breakdown:
- **Tokenization:** Text is split into subword chunks before the model ever sees it.
- **Numerical representation:** Every token becomes an ID and a vector encoding context and relationships.
- **Learned weights:** Stacked attention layers weigh how every token relates across your prompt.
- **Sequential prediction:** The model calculates probabilities for the next token, appends it, and repeats.
- **Why errors sound convincing:** Fluency is a byproduct of pattern-matching, not factual verification.

Treat AI output as a well-structured hypothesis—fast to generate, always worth verifying.

Which step of this pipeline changed how you evaluate AI answers the most?

#AI #MachineLearning #AIArchitecture #TechExplained #DigitalLiteracy

---

## 2. X 4-Image Condensed Post

**Pair these 4 slides:**
1. `01.png` — Slide 1 (The Hook)
2. `02.png` — Slide 2 (Tokenization)
3. `05.png` — Slide 5 (Prediction)
4. `07.png` — Slide 7 (The Surprise)

**Post copy:**
Your AI doesn't understand your message the way you think.

It splits text into tokens, maps them to numbers, pushes them through attention layers, and predicts one next token at a time.

Fluency is pattern-matching—not truth. Understand the machine. Question the output.

*(Character count: 271 / 280)*

---

## 3. X 8-Slide Visual Thread

**1/8** *(Attach `01.png`)*
Your AI doesn't understand your message the way you think.

Here is the eight-step mechanical journey from plain text to generated reply—without the jargon.

**2/8** *(Attach `02.png`)*
First, your message gets broken into tokens.

Before any processing begins, a tokenizer splits your prompt into small chunks: whole words, word fragments, punctuation, or spaces.

**3/8** *(Attach `03.png`)*
Those tokens become numbers.

Each chunk maps to a numeric ID and a high-dimensional vector that captures meaning, context, and relationships to other concepts.

**4/8** *(Attach `04.png`)*
Your message travels through billions of learned parameters.

Stacked attention layers weigh how every token connects to every other token across the full prompt—turning raw input into structured signal.

**5/8** *(Attach `05.png`)*
The model predicts what token comes next.

It doesn't look up a pre-written answer in a vault. It assigns probabilities across its vocabulary and selects the next piece.

**6/8** *(Attach `06.png`)*
It repeats this process, one token at a time.

Each newly chosen token feeds directly back into the prompt, extending the reply step by step until a stop signal triggers.

**7/8** *(Attach `07.png`)*
That's why AI can sound confident and still be wrong.

Smooth, authoritative phrasing comes from statistical pattern-matching—not verified belief, lived comprehension, or factual checking.

**8/8** *(Attach `08.png`)*
AI generates predictions. It doesn't guarantee truth.

Use the output as a fast, structured starting point—then check it against primary sources. Understand the technology. Question the output.

---
title: Vectors
stage: 4. Vectors
voice: en-US-AndrewNeural
rate: "-8%"
video: 04-vectors.mp4
audio: 04-vectors.mp3
---

# Vectors

Watch [04-vectors.mp4](04-vectors.mp4). Diagrams are in [04-vectors-slides](04-vectors-slides/).

## Objective

Turn every passage into a vector, and see which passage lands nearest to one question.

## Before you watch

On the sample, which passage text contains "30 days"?

## Study

An embedding is a numeric vector. Closeness is this model's idea of similar. The columns have no names. The model was not trained on your files.

Locked default: the Python package `sentence-transformers`, model `all-MiniLM-L6-v2`, vectors normalized so a dot product is cosine similarity. Embed the heading, a newline, and the passage text. A heading gives the vector a section name. You give up some accuracy on specialist jargon, and you gain a model that runs on a laptop.

```bash
python -m venv .venv
.venv/bin/pip install sentence-transformers numpy
```

Write those two packages into `requirements.txt` as well.

`src/embed.py`:

```python
import json
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from job import load_job

rows = [json.loads(line) for line in Path("data/passages.jsonl").read_text(encoding="utf-8").splitlines()]
texts = [f"{row['heading']}\n{row['text']}" if row["heading"] else row["text"] for row in rows]
model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode(texts, normalize_embeddings=True)
np.save("data/vectors.npy", vectors)
Path("data/passage_ids.json").write_text(json.dumps([row["id"] for row in rows]), encoding="utf-8")

questions = [item for item in load_job()["questions"] if item["tag"] == "answerable"]
qvecs = model.encode([questions[0]["text"]], normalize_embeddings=True)
scores = vectors @ qvecs[0]
best = int(scores.argmax())
print(rows[best]["id"], f"{float(scores[best]):.3f}", rows[best]["text"])
```

Predict before you run. For "How long do I have to return a coat?", the nearest text should be the 30-day sentence, not the Sunday sentence, and not a sentence that only shares the word return. Write down the score. Do not expect a magic number. The score is the clue you will use when you set the retrieve threshold.

## Frames

### A vector per passage

```visual
kind: title
kicker: Step 4
title: Vectors
subtitle: Closeness, not proof
```

This class turns each passage into a vector. The question becomes a vector from the same model. The nearest passage is the one with the highest dot product.

### Predict, then run

```visual
kind: space
near_a: How long do I have to return a coat?
near_b: Jackets can be returned within 30 days
far: The store is closed on Sundays
caption: Predict the nearest row before you look at the score.
```

Before you run the script, predict. The coat question should land nearer the 30-day sentence than the Sunday sentence. A sentence that only shares a word, such as return on investment, should stay far. Then run it and see if the nearest id matches the prediction.

### What gets embedded

```visual
kind: split
left_title: Passage text only
left_body: The words of the paragraph. The section name is invisible to the model.
right_title: Heading plus text
right_body: The heading, a newline, then the paragraph. This project uses this one.
```

You can embed the paragraph alone. The heading never reaches the model. This project embeds the heading, a newline, and the text, so the section name is part of the vector. The model is all-MiniLM-L6-v2. It is small and local. It is weaker on specialist jargon than a larger model.

### The files

```visual
kind: flow
steps: passages.jsonl | one normalized vector per row | data/vectors.npy | print the nearest id
```

The script reads passages.jsonl, embeds each row, and saves data/vectors.npy. It also saves the passage ids in the same order. Then it prints the nearest id and score for the first answerable question. On the sample, that id is the 30-day passage. The score is whatever the model gives you. Write it down.

### Not proof

```visual
kind: callout
label: Closeness
text: The nearest row is the model's idea of similar. Your supports phrase is the check.
```

The nearest row is not yet an answer. It is the row the model treats as similar. Class 08 checks whether the supports phrase was actually in that row.

## Check

If the Sunday sentence outranks the 30-day sentence for the coat question, which half of the run failed, the vectors or the answer text?

## Exercise

Add `requirements.txt` with `sentence-transformers` and `numpy`. Add `src/embed.py`. Running it with the project virtualenv writes `data/vectors.npy` and `data/passage_ids.json`, and prints the nearest passage for the first answerable question.

**Falsifier:** a pair that only shares keywords outranks the true paraphrase. On the sample, the Sunday sentence outranking the 30-day sentence is that failure.

**Log:** one line for step 4, with the nearest id and the score you saw.

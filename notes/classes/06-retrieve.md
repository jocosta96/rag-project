---
title: Retrieve
stage: 6. Retrieve
voice: en-US-AndrewNeural
rate: "-8%"
video: 06-retrieve.mp4
audio: 06-retrieve.mp3
---

# Retrieve

Watch [06-retrieve.mp4](06-retrieve.mp4). Diagrams are in [06-retrieve-slides](06-retrieve-slides/).

## Objective

For one question, print the nearest passages, their scores, and whether a weak match was dropped.

## Before you watch

What is stored in `data/index.npz` besides the vectors?

## Study

Top 4 is a limit, like `LIMIT 4`. It does not mean the rows are relevant. A threshold does that second job. Start at `THRESHOLD = 0.30`. If the sample coat question drops the 30-day passage, lower the constant until that passage is kept, and write the value you actually use at the top of the script.

`src/retrieve.py`:

```python
import json
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from job import load_job
from index import nearest

THRESHOLD = 0.30
model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(question: str, k=4):
    query = model.encode([question], normalize_embeddings=True)[0]
    hits = []
    for passage_id, score in nearest(query, k):
        keep = score >= THRESHOLD
        hits.append({"id": passage_id, "score": round(score, 3), "keep": keep})
    return hits

passages = {row["id"]: row for row in map(json.loads, Path("data/passages.jsonl").read_text(encoding="utf-8").splitlines())}
question = load_job()["questions"][0]
print(question["id"], question["text"])
for hit in retrieve(question["text"]):
    text = passages[hit["id"]]["text"]
    mark = "keep" if hit["keep"] else "drop"
    print(f"{mark} {hit['id']} {hit['score']} {text}")
```

On the sample, q1 should keep the 30-day passage. The Sunday passage should be lower. If a shoe sentence is in the four and its score is under the threshold, the line says drop. A dropped line must not be passed to the answer step.

## Frames

### Candidates for one question

```visual
kind: title
kicker: Step 6
title: Retrieve
subtitle: A short list, then a cutoff
```

This class embeds one question, asks the index for the nearest passages, and marks which of them are strong enough to keep.

### The limit is not a judgment

```visual
kind: flow
steps: Embed the question | Top 4 from the index | Score against the threshold | Mark keep or drop
```

The question is embedded with the same model. The index returns the top 4. That number is only a limit. Each score is then compared with the threshold. At or above it, the line says keep. Below it, the line says drop. A dropped passage does not go into the prompt.

### Two failures

```visual
kind: split
tone: warn
left_title: Right row missing
left_body: The 30-day passage is not in the four lines. The coat question only sees shoes or Sundays.
right_title: Weak row kept
right_body: The Sunday passage is in the list and marked keep. It will enter the prompt as if it answered the question.
```

The right passage can be missing from the four. Or a weak passage can be marked keep and travel into the prompt. The threshold is how you stop the second one. Start at 0.30. If the sample drops the 30-day row, lower that constant until q1 keeps it, and leave the number written in the script.

### What you should see

```visual
kind: callout
label: Sample q1
text: The 30-day passage is marked keep. A weak row is marked drop.
```

For the coat question, the 30-day passage is marked keep. A row about Sundays, or any row under the threshold, is marked drop. Write down the scores. They explain the constant you chose.

## Check

If the 30-day passage is in the four lines but marked drop, which number do you change, and which number do you leave alone?

## Exercise

Add `src/retrieve.py` with a named `THRESHOLD`. Running it prints keep or drop, the id, the score, and the text for the first question.

**Falsifier:** the supporting passage is missing from the list, or a weak match is marked keep.

**Log:** one line for step 6, with the threshold you kept and the id that was marked keep for q1.

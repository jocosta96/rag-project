---
title: The index
stage: 5. Index
voice: en-US-AndrewNeural
rate: "-8%"
video: 05-index.mp4
audio: 05-index.mp3
---

# The index

Watch [05-index.mp4](05-index.mp4). Diagrams are in [05-index-slides](05-index-slides/).

## Objective

Save the vectors so a new process can ask "who is close?" without embedding the corpus again.

## Before you watch

What did `src/embed.py` print for the first answerable question: which passage id, and what was the score?

## Study

Embedding the corpus on every question hides the cost and mixes two steps. An index is the saved matrix. This project uses a NumPy archive, not a database. You give up scale and filters. You gain a file you can open and explain.

`src/index.py`:

```python
import json
from pathlib import Path
import numpy as np

def save_index():
    vectors = np.load("data/vectors.npy")
    ids = json.loads(Path("data/passage_ids.json").read_text(encoding="utf-8"))
    np.savez("data/index.npz", vectors=vectors, ids=np.array(ids))

def nearest(query_vector, k=4):
    archive = np.load("data/index.npz", allow_pickle=False)
    vectors = archive["vectors"]
    ids = [str(item) for item in archive["ids"]]
    scores = vectors @ query_vector
    order = scores.argsort()[::-1][:k]
    return [(ids[int(i)], float(scores[int(i)])) for i in order]

if __name__ == "__main__":
    save_index()
    print("wrote data/index.npz", np.load("data/index.npz")["vectors"].shape)
```

The query vector is built in the next class. Here, prove the file opens. In a second terminal, start a new Python process, load `data/index.npz`, and print the shape. It matches `data/vectors.npy`.

**Falsifier to try after class 06 exists:** change one passage, rebuild passages and vectors and the index, and confirm the nearest id can change. If you skip the index rebuild and the lookup stays the same, the index is stale. That is the bug this file exists to make visible.

## Frames

### Save who is close

```visual
kind: title
kicker: Step 5
title: The index
subtitle: A file a new process can open
```

This class saves the vectors. An index answers who is close. It does not embed the documents again.

### Two ways to ask

```visual
kind: split
left_title: Embed the corpus every time
left_body: Every question reloads the model and rebuilds every vector. The steps are glued together.
right_title: Open data/index.npz
right_body: The vectors and the passage ids are already on disk. A new process can load them.
```

You could embed every passage on every question. The result can look right, and you would not notice a stale vector. This project writes data/index.npz with the matrix and the ids. A second process opens that file and sees the same shape as data/vectors.npy.

### What is inside

```visual
kind: cards
items: vectors = one normalized row per passage | ids = p1, p2, in the same order | lookup = dot product, top 4 ids later
```

The archive holds the vectors and the ids, in the same order as passages.jsonl. Lookup is a dot product because the vectors were normalized. The top 4 come in the next class. This class only proves the file opens in a new process.

### The stale-index bug

```visual
kind: callout
label: Falsifier
text: You change a passage, skip the rebuild, and the lookup returns the old neighbor
```

After retrieval exists, change a passage and rebuild passages, vectors, and the index. The neighbor can change. If you forget the index and the neighbor stays the same, the lookup is reading old vectors. That is a stale index.

## Check

Why is a dot product enough for similarity here, instead of a second formula?

## Exercise

Add `src/index.py`. Running it writes `data/index.npz`. A new Python process loads that file and prints a shape equal to `data/vectors.npy`.

**Falsifier:** changing a passage does not change later lookup results, because the index was not rebuilt.

**Log:** one line for step 5, with the shape you printed.

---
title: Passages
stage: 3. Passages
voice: en-US-AndrewNeural
rate: "-8%"
video: 03-passages.mp4
audio: 03-passages.mp3
---

# Passages

Watch [03-passages.mp4](03-passages.mp4). Diagrams are in [03-passages-slides](03-passages-slides/).

## Objective

Turn each document into passage rows, and say which question a row would cut in half.

## Before you watch

What does the listing print when a path in the job is not a file?

## Study

A passage is one row the retriever can return. This class locks the first grain so you can move forward.

- A line that starts with `#` is a heading. It starts a section and is not itself a passage.
- A blank line ends a paragraph. Each paragraph is one passage.
- Keep `id`, `source`, `heading`, `position`, and `text`.
- No overlap yet. Overlap copies the edge of the next paragraph into this one. It repairs a fact cut in half, and it stores text twice. Leave it off until the check shows that cut.

Worked script, `src/chunk.py`:

```python
import json
from pathlib import Path
from job import load_job

def passages(path: Path):
    heading = ""
    paragraph = []
    position = 0

    def emit(rows):
        nonlocal position
        text = " ".join(paragraph).strip()
        paragraph.clear()
        if not text:
            return
        rows.append({"id": f"p{position + 1}", "source": str(path), "heading": heading, "position": position, "text": text})
        position += 1

    rows = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.startswith("#"):
            emit(rows)
            heading = raw.lstrip("#").strip()
        elif raw.strip() == "":
            emit(rows)
        else:
            paragraph.append(raw.strip())
    emit(rows)
    return rows

out = Path("data/passages.jsonl")
out.parent.mkdir(parents=True, exist_ok=True)
with out.open("w", encoding="utf-8") as handle:
    for doc in load_job()["documents"]:
        for row in passages(Path(doc)):
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(f"{row['id']} [{row['heading']}] {row['text']}")
```

On the sample, the printout has three passages. The first contains "30 days". The second contains "10 days" and the shipping sentence together, because they share a paragraph. That second row is the coarse case. The Sunday sentence is its own row.

Your exercise is to match that shape, then read your own printout and name one question a row would cut or mix.

## Frames

### One row the retriever can return

```visual
kind: title
kicker: Step 3
title: Passages
subtitle: The grain of the evidence table
```

This class splits documents into passages. A passage is one row. Retrieval can only return a whole row, so the size of the row decides which facts travel together.

### The listing comes first

```visual
kind: callout
label: Recall
text: A path that prints MISSING is not ready to split
```

The corpus listing has to say ok before you split. You cannot chunk a file the listing marked MISSING.

### Two bad grains

```visual
kind: split
tone: warn
left_title: Too coarse
left_body: Shoes ship in 3 business days, and shoe returns are refused after 10 days, in one row. A coat question still receives the shipping fact.
right_title: Too fine
right_body: The jacket sentence is cut after "returned within". The next row starts at "30 days of delivery."
note: This class splits on headings, then on blank lines. Overlap stays off.
```

The sample shows both risks. The shoe sentences share a paragraph, so they become one row. A question about shipping receives the return rule too. If you cut the jacket sentence in half, neither row carries the full fact. The rule for this project is headings, then blank lines. Overlap stays off until a check shows a fact cut at the boundary.

### What each row keeps

```visual
kind: cards
items: id = p1, p2, in order | source = the file path | heading = the latest markdown heading | text = the paragraph
```

Each row stores an id, the source path, the heading, the position, and the text. The sample yields three rows. The first text contains 30 days. The second contains 10 days. The third says the store is closed on Sundays.

### Your turn

```visual
kind: list
items: Run src/chunk.py and write data/passages.jsonl | Match the three sample rows if you use the sample | On your files, name one question a row would mix or cut
```

Create the script. Run it. Write data/passages.jsonl. If you use the sample, the 30-day sentence and the 10-day sentence are in different rows, and the shipping sentence shares the shoe row. On your own files, write down one question that your grain would mix or cut.

## Check

In the sample, why do the shipping sentence and the 10-day sentence land in the same passage?

## Exercise

Add `src/chunk.py`. Running it writes `data/passages.jsonl` and prints each passage. Sample users see three passages, with "30 days" and "10 days" in different rows.

**Falsifier:** the passage you would show for your best question is mostly about something else, or it is missing the sentence that carries the fact.

**Log:** one line for step 3, including the question your grain would mix or cut.

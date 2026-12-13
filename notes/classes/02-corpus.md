---
title: The corpus
stage: 2. Corpus
voice: en-US-AndrewNeural
rate: "-8%"
video: 02-corpus.mp4
audio: 02-corpus.mp3
---

# The corpus

Watch [02-corpus.mp4](02-corpus.mp4). Diagrams are in [02-corpus-slides](02-corpus-slides/).

## Objective

Every path in `data/job.md` is a real file, and a script prints that fact.

## Before you watch

What does an answerable question need in the job file, besides the question text?

## Study

A corpus is the set of files the job is allowed to read. A path with no bytes is not a document. The worked example is the store policy in [the learning plan](learning-plan.md). Save that text as `data/corpus/returns-policy.txt` if you are using the sample.

`src/job.py` parses the job. `src/list_corpus.py` prints one line per path.

```python
from pathlib import Path

def load_job(path="data/job.md"):
    who = cost = ""
    documents = []
    questions = []
    section = None
    current = None
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("who:"):
            who = line.split(":", 1)[1].strip()
        elif line.startswith("bad_answer_cost:"):
            cost = line.split(":", 1)[1].strip()
        elif line == "## Documents":
            section = "docs"
        elif line == "## Questions":
            section = "questions"
        elif line.startswith("### ") and section == "questions":
            current = {"id": line[4:].strip(), "tag": "", "text": "", "supports": "", "fluent_wrong": ""}
            questions.append(current)
        elif section == "docs" and line.startswith("- "):
            documents.append(line[2:].strip())
        elif current and ":" in line and not line.startswith("#"):
            key, value = line.split(":", 1)
            key = key.strip()
            if key in current:
                current[key] = value.strip()
    return {"who": who, "bad_answer_cost": cost, "documents": documents, "questions": questions}
```

```python
from pathlib import Path
from job import load_job

for doc in load_job()["documents"]:
    path = Path(doc)
    if path.is_file():
        print(f"ok {doc} {path.stat().st_size}")
    else:
        print(f"MISSING {doc}")
```

Run it from the project root so `src` is not required on the path: `PYTHONPATH=src python src/list_corpus.py`.

Sample output has one `ok` line and no `MISSING` line. A missing file is the failure this class exists to catch.

## Frames

### The files the run may read

```visual
kind: title
kicker: Step 2
title: The corpus
subtitle: Every path in the job is a real file
```

This class adds the documents. The job already names the paths. The corpus is those files, on disk, with bytes in them.

### Before you trust a path

```visual
kind: split
left_title: In the job
left_body: data/corpus/returns-policy.txt is listed under Documents.
right_title: On disk
right_body: That path is a file. Its size is greater than zero.
```

Recall the job. An answerable question needs a supports phrase that really appears in a document. A path in the job is a claim that a file exists. This class checks the claim.

### The sample

```visual
kind: cards
items: Returns = jackets within 30 days | Shoes = ship in 3 days, returns after 10 days are refused | Other = the store is closed on Sundays
```

The worked corpus is a short returns policy. Jackets can be returned within 30 days of delivery. Shoes ship in 3 business days, and shoe returns are refused after 10 days. The store is closed on Sundays. Save that text if you are using the sample. Your own files replace it later, in the same folder.

### What the script prints

```visual
kind: flow
steps: Read the job | Open each path | Print ok and the size | Print MISSING when the file is absent
```

The listing script reads the job, opens each path, and prints ok plus the size. When the file is absent, it prints MISSING. Run it from the project root. The sample prints one ok line and no MISSING line.

### The failure

```visual
kind: callout
label: Not a corpus
text: The job names a path, and the listing prints MISSING
```

A named path with no file is not a document. Later steps would split and embed nothing, and the check would look like a model failure. It is a missing file.

### Your turn

```visual
kind: list
items: Save the sample or your real files under data/corpus | Point data/job.md at those paths | Run the listing until every line says ok
```

Create src/job.py and src/list_corpus.py from the worked scripts. Put the files in data/corpus. Point the job at them. Run the listing until every line says ok. Then add your real documents the same way, before the check class.

## Check

Which line in the listing would prove the job is ahead of the files?

## Exercise

Add `src/job.py` and `src/list_corpus.py`. Put the sample policy, or your real documents, in `data/corpus/`. Every path under Documents prints `ok` and a size.

**Falsifier:** the job names a document the listing does not show.

**Log:** one line in `notes/learning-log.md` for step 2.

---
title: Check the run
stage: 8. Check
voice: en-US-AndrewNeural
rate: "-8%"
video: 08-check.mp4
audio: 08-check.mp3
---

# Check the run

Watch [08-check.mp4](08-check.mp4). Diagrams are in [08-check-slides](08-check-slides/).

## Objective

Score retrieval and the answer separately for every question in the job.

## Before you watch

For the CEO question, what is the required answer text?

## Study

One printout has to show which half failed. Otherwise you will repair the wrong step.

Rules:

- Retrieval, answerable question: pass when a kept passage contains the `supports` phrase.
- Retrieval, refuse question: pass when no kept passage contains `fluent_wrong`. A refuse question may still retrieve unrelated rows.
- Answer, answerable: pass when the answer file cites an id that was kept, and that passage contains `supports`.
- Answer, refuse: pass when the answer text is exactly `not in the packet`.

`src/check.py`:

```python
import json
from pathlib import Path
from job import load_job
from retrieve import retrieve

def load_passages():
    rows = {}
    for line in Path("data/passages.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        rows[row["id"]] = row
    return rows

def load_answer(question_id):
    data = {"passage_ids": "", "answer": ""}
    path = Path("data/answers") / f"{question_id}.txt"
    if not path.is_file():
        return data
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        if key.strip() in data:
            data[key.strip()] = value.strip()
    return data

rows = load_passages()
for question in load_job()["questions"]:
    kept = [hit["id"] for hit in retrieve(question["text"]) if hit["keep"]]
    kept_text = " ".join(rows[item]["text"] for item in kept if item in rows)
    if question["tag"] == "answerable":
        retrieval_ok = bool(question["supports"]) and question["supports"] in kept_text
    else:
        wrong = question["fluent_wrong"]
        retrieval_ok = (not wrong) or (wrong not in kept_text)
    print(f"{question['id']} retrieval {'PASS' if retrieval_ok else 'FAIL'}")
    written = load_answer(question["id"])
    cited = [part.strip() for part in written["passage_ids"].split(",") if part.strip()]
    if question["tag"] == "refuse":
        answer_ok = written["answer"] == "not in the packet"
    else:
        answer_ok = bool(cited) and all(item in kept for item in cited) and any(
            question["supports"] in rows.get(item, {}).get("text", "") for item in cited
        )
    print(f"{question['id']} answer {'PASS' if answer_ok else 'FAIL'}")
```

It prints two lines per question:

```text
q1 retrieval PASS p1
q1 answer PASS
q3 retrieval PASS
q3 answer PASS
q1 retrieval FAIL
q1 answer FAIL
```

Save the run:

```bash
PYTHONPATH=src .venv/bin/python src/check.py | tee data/check-before.txt
```

Use your virtualenv only if class 04 created one. The sample, with the worked answers, should pass q1 and the shoe question on both lines, and pass the CEO question on both lines. If your own documents are now in the job, those questions are the ones that matter. A fail is a result, not a broken class. Write which half failed.

## Frames

### Two scores, not one

```visual
kind: title
kicker: Step 8
title: Check the run
subtitle: Retrieval, then the answer
```

This class scores every question in the job twice. One score is retrieval. The other is the answer. A single pass would hide which half broke.

### What each score means

```visual
kind: split
left_title: Retrieval
left_body: An answerable question passes when a kept passage contains the supports phrase. A refuse question passes when the fluent wrong sentence was not kept.
right_title: Answer
right_body: An answerable question passes when it cites that kept passage. A refuse question passes only when the text is not in the packet.
```

Retrieval does not read the prose of your answer. It asks whether the right row was kept, or whether a refuse question kept the poison sentence. The answer score reads the file you wrote. Citing the right id passes. Fourteen days, with the right id, fails the answer and can still pass retrieval.

### How to read a fail

```visual
kind: cards
items: retrieval FAIL = the supports phrase was not in a kept row | answer FAIL = the citation or the words left the row | both FAIL = fix retrieval first | both PASS = that question is not your repair target
```

If retrieval fails, do not edit the prose yet. The row never arrived. If retrieval passes and the answer fails, the row arrived and the writing left it. If both fail, fix retrieval first, because the answer had nothing honest to cite. If both pass, that question is not the one you will repair.

### Save the printout

```visual
kind: callout
label: data/check-before.txt
text: Two lines per question. This file is the before picture.
```

Save the printout as data/check-before.txt. The repair class runs the same script again and writes data/check-after.txt. Without the before file, you cannot tell what the change did.

## Check

q1 retrieval PASS and q1 answer FAIL. Which file do you open first, the passage jsonl or the answer file?

## Exercise

Add `src/check.py`. Running it prints a retrieval line and an answer line for every question. Save that printout as `data/check-before.txt`.

**Falsifier:** you cannot tell from the printout whether a failure was retrieval or the answer.

**Log:** one line for step 8 with the question you would repair, and which of the two scores failed.

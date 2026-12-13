---
title: The answer
stage: 7. Answer
voice: en-US-AndrewNeural
rate: "-8%"
video: 07-answer.mp4
audio: 07-answer.mp3
---

# The answer

Watch [07-answer.mp4](07-answer.mp4). Diagrams are in [07-answer-slides](07-answer-slides/).

## Objective

Write one answer that cites only kept passages, and one refusal that says the packet is insufficient.

## Before you watch

On your last retrieve printout, which passage id was marked keep for the coat question?

## Study

The model, or you, may use only rows marked keep. A fluent sentence with no kept row is a hallucination. This step does not need an API key. You may write the answer yourself from the packet, or paste the same prompt into a model. The required shape does not change.

Save this as `src/prompt.txt`:

```text
Answer only from the passages below. Cite the passage id for every factual sentence.
If the passages do not contain the answer, reply with exactly: not in the packet

Question: {question}

Passages:
{passages}
```

`{passages}` is only the kept rows, each as `id: text`. Dropped rows are omitted. If none were kept, the passage block is empty and the answer is `not in the packet`.

Write one file per question, `data/answers/q1.txt`:

```text
passage_ids: p1
answer: Jackets can be returned within 30 days of delivery.
```

For the CEO question, `data/answers/q3.txt`:

```text
passage_ids:
answer: not in the packet
```

A refusal that says "The CEO prefers blue" fails, even if it sounds modest. That sentence was the fluent wrong example. It is not in the policy.

`src/answer.py` fills the prompt from kept rows only and writes `data/prompts/q1.txt`. You then write the answer file. If you call a model, it must see that filled prompt and no other text from the corpus.

```python
import json
from pathlib import Path
from job import load_job
from retrieve import retrieve

template = Path("src/prompt.txt").read_text(encoding="utf-8")
rows = {}
for line in Path("data/passages.jsonl").read_text(encoding="utf-8").splitlines():
    row = json.loads(line)
    rows[row["id"]] = row
Path("data/prompts").mkdir(parents=True, exist_ok=True)
for question in load_job()["questions"]:
    kept = [hit for hit in retrieve(question["text"]) if hit["keep"]]
    block = "\n".join(f"{hit['id']}: {rows[hit['id']]['text']}" for hit in kept) or "(none)"
    filled = template.replace("{question}", question["text"]).replace("{passages}", block)
    Path("data/prompts", f"{question['id']}.txt").write_text(filled, encoding="utf-8")
    print(question["id"], "kept", ",".join(hit["id"] for hit in kept) or "none")
```

## Frames

### Only the kept rows

```visual
kind: title
kicker: Step 7
title: The answer
subtitle: Cite a kept passage, or refuse
```

This class writes the answer. The writer may use only passages the retrieve step marked keep.

### The packet

```visual
kind: split
left_title: You pass in
left_body: The question, plus each kept passage as an id and its text. Dropped passages are left out.
right_title: The writer
right_body: Cites those ids, or answers with the words not in the packet.
```

Picture the analyst again. You hand over the kept extract. The writer cites the passage id for a fact, or says not in the packet. A dropped Sunday sentence is not in the extract, so it cannot be used.

### Two replies on the sample

```visual
kind: split
tone: warn
left_title: Coat question
left_body: passage p1. Jackets can be returned within 30 days of delivery.
right_title: CEO question
right_body: The packet does not say. The answer is exactly not in the packet. Blue is the fluent wrong sentence.
```

The coat question cites the 30-day passage and uses its words. Fourteen days would be a failure even if the right row was retrieved. The CEO question has no supporting row. The answer is exactly not in the packet. The sentence about blue is the hallucination this step exists to refuse.

### The prompt rule

```visual
kind: callout
label: Instruction
text: Use only these passages. If they do not contain the answer, say not in the packet.
```

The prompt says that in one place, src/prompt.txt. You fill the question and the kept passages, and you save the filled prompt so you can audit it. You can write the answer yourself or send that same text to a model. The corpus does not get a second, secret path in.

## Check

The 30-day passage was kept, and the answer says 14 days. Is that a retrieve failure or an answer failure?

## Exercise

Add `src/prompt.txt` and a way to write the filled prompt for each question. Add `data/answers/` with one file per question in the job. At least one answerable question cites a kept passage id whose text contains the `supports` phrase. At least one refuse question is exactly `not in the packet`.

**Falsifier:** the refusal contains a confident fact, or a cited passage does not contain the claim.

**Log:** one line for step 7 naming the cited id and the refuse id.

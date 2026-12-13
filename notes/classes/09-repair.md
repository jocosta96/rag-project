---
title: Repair one failure
stage: 9. Repair
voice: en-US-AndrewNeural
rate: "-8%"
video: 09-repair.mp4
audio: 09-repair.mp3
---

# Repair one failure

Watch [09-repair.mp4](09-repair.mp4). Diagrams are in [09-repair-slides](09-repair-slides/).

## Objective

Change one earlier step, predict which question will flip, and compare the two check files.

## Before you watch

In `data/check-before.txt`, which question failed, and was the failed line retrieval or answer?

## Study

A repair that changes the chunker, the threshold, and the prompt at once cannot be interpreted. One knob.

| If the failed line was | The knob you may turn |
|------------------------|------------------------|
| retrieval, right row missing | passage grain, or the embedded text (heading on or off) |
| retrieval, weak row kept | `THRESHOLD` |
| answer, right row was kept | the prompt or the answer file only |
| both | retrieval first |

Write `notes/repair.md` before you edit code:

```text
question: q1
failed line: retrieval
knob: THRESHOLD from 0.30 to 0.22
predict: q1 retrieval flips to PASS
should stay failed: none
```

Then change only that knob, rerun from the earliest step your knob touches, and save:

```bash
PYTHONPATH=src .venv/bin/python src/check.py | tee data/check-after.txt
```

If you change chunking, rerun chunk, embed, index, then check. If you only change `THRESHOLD`, rerun check. If a question that passed now fails, the repair is not done. Revert or adjust that one knob. Do not add a second knob in the same pass.

The project is finished when the after file exists and the log says whether your prediction happened.

## Frames

### One knob

```visual
kind: title
kicker: Step 9
title: Repair
subtitle: Predict, change one thing, check again
```

This class changes one earlier step. You predict which question flips, then you run the same check and compare the two files.

### Choose from the failed line

```visual
kind: cards
items: Right row missing = change the grain or the embedded text | Weak row kept = change the threshold | Right row kept, bad answer = change the prompt or the answer | Both lines failed = repair retrieval first
```

Read the failed line. A missing row is a passage or embedding problem. A weak row marked keep is the threshold. A kept row with a bad answer is the writing. When both lines fail, repair retrieval first. The answer had no honest row to cite.

### Write the prediction first

```visual
kind: callout
label: notes/repair.md
text: Name the question, the knob, the flip you expect, and what should stay failed
```

Write notes/repair.md before you edit. Name the question, the failed line, the single knob, the flip you expect, and which question should stay failed. A prediction written after the new printout does not teach you anything.

### Compare the two files

```visual
kind: flow
steps: check-before.txt | one knob | rerun only what that knob touches | check-after.txt
```

Keep data/check-before.txt. Change one knob. Rerun only the steps that knob touches. A threshold change needs a new check. A chunk change needs new passages, vectors, and an index, then the check. Save data/check-after.txt. If a question that passed now fails, undo that knob. Do not add a second change in the same pass.

## Check

Your prediction said q1 retrieval would flip to pass. The after file shows q1 still failing, and q2 now failing. What do you do with the knob?

## Exercise

Add `notes/repair.md` with the prediction before you edit. Change one knob. Save `data/check-after.txt`.

**Falsifier:** the change fixes a different question than the one you named, or it breaks a question that used to pass.

**Done:** the after file exists, and your log says whether the prediction happened. That is the end of the road.

---
name: class-recorder
description: >-
  Writes a class guide and renders it as a video with diagrams, plus the
  narration audio, from the same markdown file. Use when the user asks for a
  class, a lesson, a video, an audio explanation, a guide for later, or the
  next session in this project.
---

# Class recorder

A class is one markdown guide in `notes/classes/`. The `## Frames` section is the video: each frame has a `visual` diagram and the narration spoken over it. The voice is `en-US-AndrewNeural` at rate `-8%`, unless the learner asks for a change.

Read [template.md](template.md) before writing a class. Stage content comes from the `rag-build-coach` skill. Teach the turn with the `socratic-teacher` skill. One class, one decision. Thread one concrete example through the frames.

## Save a class

1. Take the next row in [notes/classes/index.md](../../../notes/classes/index.md) whose video is not recorded. That row's place is fixed by [the build order](../rag-build-coach/curriculum.md). File name: `notes/classes/NN-short-slug.md`. Record it only after the previous step's artifact is in the repo.
2. Write Study for rereading, Frames for this step only, then Check and Exercise. The exercise is the artifact that row adds, a file or a function in the repo.
3. Narration rules: short sentences, no tables, no code. About three to five minutes in total. The diagram carries the example. The narration says what the diagram means.
4. Render it:

```bash
.venv-tts/bin/python .cursor/skills/class-recorder/scripts/render_class.py notes/classes/NN-short-slug.md
```

`--slides-only` writes the pngs without calling the voice. `--dry-run` prints the frames.

If `.venv-tts` is missing, create it and install from [scripts/requirements.txt](scripts/requirements.txt). Do not add those packages to the RAG application dependencies.

5. Add one row to `notes/classes/index.md`.
6. Tell the learner the video path, the guide path, and the slides folder. If a player already has the file open, tell them to reload it.

## What the script writes

- `NN-short-slug.mp4`, one still diagram per frame, with that frame's narration.
- `NN-short-slug.mp3`, the same narration.
- `NN-short-slug-slides/`, the png diagrams.

Diagram kinds: `title`, `flow`, `split`, `callout`, `cards`, `space`, `budget`, `list`. A `split` with `tone: warn` marks the right side as a failure.

## Do not

- Record the next class in the middle of a build, before the previous artifact exists. A full roadmap written in advance is allowed when the learner asks for every class up front. They still do the exercises in order.
- Record a class that stacks the next step.
- Change the voice or the rate inside a class the learner has already accepted.
- Put a table or code in the narration. Put the structure in the `visual` block.

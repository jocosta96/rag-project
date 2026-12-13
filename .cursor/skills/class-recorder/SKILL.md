---
name: class-recorder
description: >-
  Writes a class guide and records it as an mp3 in the same neural voice as
  the RAG introduction. Use when the user asks for a class, a lesson, an audio
  explanation, a guide for later, or the next session in this project.
---

# Class recorder

A class is a markdown guide in `notes/classes/` plus an mp3 of its Spoken section. The voice for this project is `en-US-AndrewNeural` at rate `-8%`, unless the learner asks for a change.

Read [template.md](template.md) before writing a class. Stage content comes from the `rag-build-coach` skill. Teach the turn with the `socratic-teacher` skill. One class, one decision.

## Save a class

1. Take the next number from [notes/classes/index.md](../../../notes/classes/index.md). File name: `notes/classes/NN-short-slug.md`.
2. Write the guide from the template. Study is the reread version. Spoken is what the voice will say.
3. Spoken rules: short sentences, no tables, no code, no symbols. About three to four minutes when read aloud. Open with what the class is. Close with the exercise in one breath.
4. Record it:

```bash
.venv-tts/bin/python .cursor/skills/class-recorder/scripts/speak_class.py notes/classes/NN-short-slug.md
```

If `.venv-tts` is missing, create it and install `edge-tts` from [scripts/requirements.txt](scripts/requirements.txt). Do not add that package to the RAG application dependencies.

5. Add one row to `notes/classes/index.md`.
6. Tell the learner the guide path and the mp3 path. If they already had the mp3 open, tell them to reload it.

## Spoken section only

The script reads frontmatter `voice` and `rate`, then speaks the `## Spoken` section, and writes `NN-short-slug.mp3` beside the guide. Pass `--dry-run` to print the text and the output path without calling the voice.

## Do not

- Record a class that stacks the next stage.
- Change the voice or the rate inside a class the learner has already accepted.
- Paste the Study tables into Spoken. Rewrite them as sentences.

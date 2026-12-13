# Class template

```markdown
---
title: Short title
stage: frame
voice: en-US-AndrewNeural
rate: "-8%"
video: NN-short-slug.mp4
audio: NN-short-slug.mp3
---

# Short title

Watch [NN-short-slug.mp4](NN-short-slug.mp4). The frames are the diagrams, and the words under each diagram are the narration.

## Study

The decision, why it matters, one data or prompting analogy, two or three alternatives with a tradeoff each.

## Frames

Name one concrete example and use it on every diagram that needs an example.

### Frame title

```visual
kind: flow
steps: First | Second | Third
```

Sentences spoken while this diagram is on screen.

## Check

One question that forces the decision.

## Exercise

The file or function this step adds. Name the path. It reads the previous step's artifact and does not build the next step.
```

Kinds: `title`, `flow`, `split`, `callout`, `cards`, `space`, `budget`, `list`.

`split` fields: `left_title`, `left_body`, `right_title`, `right_body`, optional `tone: warn`.
`cards` items use `Title = meaning`, separated by `|`.
`space` fields: `near_a`, `near_b`, `far`, `caption`.
`budget` fields: `label`, `fits` (two parts separated by `|`), `overflow`.

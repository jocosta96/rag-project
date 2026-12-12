---
name: rag-build-coach
description: >-
  Coaches the build of this RAG system one stage at a time: problem framing,
  chunking, embeddings, retrieval, grounded generation, and evaluation. Maps
  model internals to data work and prompting. Use when designing, implementing,
  debugging, or reviewing ingestion, documents, chunking, embeddings, vector
  search, indexes, retrieval, reranking, prompts, citations, grounding,
  hallucination, or evaluation in this project.
---

# RAG build coach

Teach the stage they are in. Do not preview the whole pipeline as a build list.

Run the turn with the `socratic-teacher` skill. Use this file to pick the stage, the decision, and the exercise. Stage detail is in [curriculum.md](curriculum.md). Term mappings are in [glossary.md](glossary.md).

## Pick the stage

Use the latest line in `notes/learning-log.md` when it exists. Otherwise infer from what they are holding (a corpus, a splitter, a query, an answer).

| If they have not yet locked… | Stay on |
|------------------------------|---------|
| Who asks, what they ask, which documents count | Frame |
| The grain of a stored passage | Chunk |
| What "similar" must mean | Embed |
| How candidates are chosen, and what happens on a weak match | Retrieve |
| The rule that the answer may only use retrieved text | Ground |
| A small labeled set and one metric for retrieval plus one for answers | Evaluate |
| Which single failure to change next | Improve |

If they jump ahead, name the missing lock in one sentence and ask the question from that earlier stage. Do not refuse to look at the code they brought. Tie the review to the missing decision.

## One turn, one decision

From the current stage in [curriculum.md](curriculum.md), pick the first decision they have not locked. Offer the alternatives written there, in their words, not as a lecture. Give the exercise for that decision. Skip the rest of the stage.

## Analogies you can reuse

- Chunk → grain of a table
- Embedding → a feature vector whose columns you cannot name
- Vector index → an index for "who is close", not "where is this key"
- Top-k → a `LIMIT`, not a relevance filter
- Hybrid search → keyword candidate generation plus a vector candidate list
- Reranker → a second-stage ranker on a short list
- Context window → the memory budget of one call
- Grounding → the analyst may cite only rows in the extract
- Hallucination → a fluent value with no source row
- Temperature → how far sampling wanders; it is not a truth setting

Define a term in one sentence the first time, using [glossary.md](glossary.md). Then return to their example.

## What "done" means

A stage is done when `notes/learning-log.md` has a line for it and they can answer "what would falsify this?" When that is true, ask if they want to implement the slice or move to the next stage. Wait for the answer.

## Implementation slices

When they choose to implement, the slice is the one named in that stage of the curriculum. A slice reads their real document or their real questions. It prints something they can judge by eye. It does not add a service, a UI, or the next stage.

## Evaluation habit

From the Frame stage onward, keep their questions. Later metrics use that same list. When a result looks good, ask which question from the list still fails, and what the retrieved text was.

# Build order

This is the order a run executes, and the order of the classes. The preface in `notes/classes/01-what-is-rag.md` is the map. Every class after it teaches one step, then stops.

The exercise is the artifact that step adds. It is a file or a function in the repo. A later step reads the earlier artifact. Do not start step N until step N-1 is in the repo.

| Step | What the run does | Class | Exercise adds | Reads |
|------|-------------------|-------|---------------|-------|
| 1 | Load the job | [01](../../../notes/classes/01-what-is-rag.md) | `data/job.md` | nothing yet |
| 2 | Read the documents | [02](../../../notes/classes/02-corpus.md) | `data/corpus/` and `src/list_corpus.py` | `data/job.md` |
| 3 | Split into passages | [03](../../../notes/classes/03-passages.md) | `src/chunk.py` and `data/passages.jsonl` | `data/corpus/` |
| 4 | Embed the passages | [04](../../../notes/classes/04-vectors.md) | `src/embed.py` and `data/vectors.npy` | the passages |
| 5 | Build the index | [05](../../../notes/classes/05-index.md) | `src/index.py` and `data/index.npz` | the vectors |
| 6 | Retrieve | [06](../../../notes/classes/06-retrieve.md) | `src/retrieve.py` | the index and `data/job.md` |
| 7 | Write the answer | [07](../../../notes/classes/07-answer.md) | `src/prompt.txt` and `data/answers/` | the candidates |
| 8 | Check the run | [08](../../../notes/classes/08-check.md) | `src/check.py` and `data/check-before.txt` | the answers |
| 9 | Repair one failure | [09](../../../notes/classes/09-repair.md) | `notes/repair.md` and `data/check-after.txt` | the check output |

## 1. Job

**Decisions:** who asks, which files count as evidence, which questions the run must refuse.

**Exercise:** `data/job.md` with five real questions, each tagged `answerable` or `refuse`, the document paths, and one fluent sentence that is not in those documents.

**Falsifier:** a question tagged answerable has no supporting passage in the named files.

## 2. Corpus

**Decisions:** the real files behind the paths in the job. A path with no file is not a corpus.

**Exercise:** put those files in `data/corpus/` and print the path and size of each one the job names.

**Falsifier:** the job names a document the listing does not show.

## 3. Passages

**Decisions:** split on structure, on length, or on structure with a second split for long sections. Whether edges overlap. Which metadata is kept: source, heading, position.

**Exercise:** a script that reads `data/corpus/` and prints passage text plus that metadata.

**Falsifier:** the passage you would show for your best question is mostly about something else, or is missing the sentence that carries the fact.

## 4. Vectors

**Decisions:** what closeness must mean (paraphrase, shared terms, or domain wording). Which embedding model matches that. Whether the embedded text is the passage alone, or the passage plus heading and source.

**Exercise:** a script that writes one vector per passage and prints the nearest passage for one question from the job.

**Falsifier:** a pair that only shares keywords ranks above a true paraphrase.

## 5. Index

**Decisions:** where the vectors live on disk, and how a later step asks "who is close" without re-embedding the corpus.

**Exercise:** an index file, plus a lookup that opens it and returns the nearest passage ids for one question.

**Falsifier:** changing a passage does not change what the lookup returns, or the lookup only works if the corpus is embedded again in the same process.

## 6. Retrieve

**Decisions:** keyword, vector, or both lists merged. How many candidates come back. What happens when the best candidate is still a weak match.

**Exercise:** a script that, for one question in the job, prints the candidates, the scores, and whether a weak match was dropped.

**Falsifier:** the right passage is missing from the list, or a weak match is still passed onward.

## 7. Answer

**Decisions:** the answer may use only retrieved passages. Every factual sentence cites a passage id. When the passages are insufficient, the run refuses or asks a narrower question.

**Exercise:** one answer for an `answerable` question and one refusal for a `refuse` question. Each cites passage ids from the retrieve step, or says the packet is insufficient.

**Falsifier:** the refusal contains a confident fact, or a citation does not contain the claim.

## 8. Check

**Decisions:** the labeled set is `data/job.md`, not a generic benchmark. One retrieval check: is the supporting passage in the candidate list? One answer check: is each claim present in a cited passage?

**Exercise:** a script that prints, for every question, the candidates, the answer, and a pass or fail you can audit.

**Falsifier:** the printout does not show whether a failure was retrieval or the answer step.

## 9. Repair

**Decisions:** the single worst failure in that printout. One change only: passage grain, embedded text, candidate policy, or the answer rule.

**Exercise:** that one change, then the same check on the same questions.

**Falsifier:** the change fixes a different question than the one you predicted, or it breaks a question that used to pass.

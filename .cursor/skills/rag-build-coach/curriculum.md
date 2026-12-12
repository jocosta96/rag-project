# Curriculum

Each stage has decisions they own, a slice to implement after they choose, and an exercise. Lock one decision per turn.

## Frame

**Decisions**

- Who asks, and what a useful answer changes for them.
- Which documents are allowed as evidence.
- Which questions the system must refuse because the documents do not contain the answer.

**Slice:** a text file of questions, each tagged `answerable` or `refuse`, plus one sentence saying what a bad answer costs.

**Exercise:** Write five questions a real user will ask. For one of them, write a sentence that is fluent and wrong because it is not in the documents.

**Falsifier:** A question you tagged answerable has no supporting passage.

## Chunk

**Decisions**

- Split on structure, on length, or on structure with a second split for long sections.
- Whether edges overlap.
- Which metadata is kept (source, heading, position).

**Slice:** a function that turns one real document into passages and prints passage text plus metadata.

**Exercise:** Mark splits on one document. Name one question the split answers and one it cuts in half.

**Falsifier:** The passage you would show the model for your best question is mostly about something else, or is missing the sentence that carries the fact.

## Embed

**Decisions**

- What closeness must mean here: paraphrase, shared terms, or domain wording.
- Which embedding model matches that meaning.
- What text is embedded: the passage alone, or the passage plus heading and source.

**Slice:** embed three passages and one query from their file, and print the nearest passage.

**Exercise:** Write three query/passage pairs that should land near each other, and one pair that shares keywords but should stay far.

**Falsifier:** The keyword-only pair ranks above a true paraphrase.

## Retrieve

**Decisions**

- Keyword, vector, or both lists merged.
- How many candidates come back.
- What the system does when the best candidate is still a weak match.

**Slice:** given one query, print the candidates and the score, using the passages from the Chunk slice.

**Exercise:** For one query, write what a keyword search will find and what it will miss.

**Falsifier:** The right passage is missing from the list, or a weak match is still passed to the model.

## Ground

**Decisions**

- The answer may use only retrieved passages.
- Every factual sentence cites a passage id.
- The reply when passages are insufficient: refuse, or ask a narrower question.

**Slice:** a prompt that includes only the retrieved passages, plus one call or a dry-run print of that prompt, for one answerable question and one refuse question.

**Exercise:** Write the instruction you would give a junior analyst who may use only a packet of excerpts and must say "not in the packet".

**Falsifier:** The model answers the refuse question with a confident fact, or cites a passage that does not contain the claim.

## Evaluate

**Decisions**

- The labeled set is their question file, grown, not a generic benchmark.
- One retrieval check: is the supporting passage in the candidate list?
- One answer check: is each claim present in a cited passage?

**Slice:** a small runner that prints, for each question, the candidates, the answer, and a pass/fail they can audit.

**Exercise:** Label ten questions answerable or refuse. For three answerable ones, paste the passage that must be retrieved.

**Falsifier:** You cannot tell, from the printout, whether a failure was retrieval or the answer step.

## Improve

**Decisions**

- The single worst failure in that printout.
- One change: chunk grain, embedded text, candidate policy, or grounding rule.

**Slice:** that one change, then the same runner again, on the same questions.

**Exercise:** Before changing anything, predict which questions will flip from fail to pass, and which should stay failed.

**Falsifier:** The change fixes a different question than the one you predicted, or it breaks a question that used to pass.

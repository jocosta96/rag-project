# Learning plan

You build the project. Each class is one step of a run. You watch it, then you add the artifact that step leaves on disk. The next class reads that artifact. The map video is [01-what-is-rag.md](01-what-is-rag.md). The order is fixed in [index.md](index.md).

## How a session works

Use this every time. It is the method, not extra homework.

1. Read the objective. One sentence, before the video.
2. Answer "Before you watch" from memory. This is retrieval practice. If you cannot answer, look back one class, then continue.
3. Watch the video once. The diagram and the voice carry the same example, a store returns policy. That pairing is dual coding: a picture plus words for one idea.
4. Read the worked script in Study. Run it until the sample output matches. Copying the worked example is the point of this pass. You are learning the shape.
5. Point the same script at your own `data/job.md`. This is transfer. The sample is the answer key. Your files are the problem.
6. Write the falsifier result in `notes/learning-log.md` as one line: date, step, what you built, what would prove it wrong, and whether that already happened.
7. Open the next class only after the artifact exists.

When you are stuck, replay the one frame that shows the failure, and compare your printout to the sample. Do not skip ahead. A later script cannot repair a missing file.

## What you are building

A run loads a job, reads documents, splits them into passages, embeds the passages, saves an index, retrieves candidates for a question, writes an answer that may cite only those candidates, then checks every question. The last class changes one earlier step and runs the check again.

No service. No interface. Python, the standard library, NumPy, and one local embedding model.

| Step | Class | You add | Done when |
|------|-------|---------|-----------|
| 1 | [What RAG is](01-what-is-rag.md) | `data/job.md` | Five tagged questions, paths, one refuse case |
| 2 | [Corpus](02-corpus.md) | `data/corpus/` and `src/job.py` | Every path in the job is `ok` in the listing |
| 3 | [Passages](03-passages.md) | `src/chunk.py`, `data/passages.jsonl` | Sample passages match, then yours print |
| 4 | [Vectors](04-vectors.md) | `src/embed.py`, `data/vectors.npy` | Sample q1's nearest passage is the 30-day rule |
| 5 | [Index](05-index.md) | `src/index.py`, `data/index.npz` | A fresh process returns the same nearest id |
| 6 | [Retrieve](06-retrieve.md) | `src/retrieve.py` | Candidates print, and a weak match is marked dropped |
| 7 | [Answer](07-answer.md) | `src/prompt.txt`, `data/answers/` | One cited answer and one `not in the packet` |
| 8 | [Check](08-check.md) | `src/check.py`, `data/check-before.txt` | Each question shows retrieval and answer separately |
| 9 | [Repair](09-repair.md) | `notes/repair.md`, `data/check-after.txt` | One predicted change, then the same check |

The project is finished when `data/check-after.txt` exists and you can point at one failure that was retrieval, or one that was the answer, and say which knob you turned.

## Job file

Create `data/job.md` in this shape. Later scripts parse these field names.

```markdown
# Job

who: a customer of the store
bad_answer_cost: a wrong return window becomes a refund dispute

## Documents
- data/corpus/returns-policy.txt

## Questions

### q1
tag: answerable
text: How long do I have to return a coat?
supports: 30 days

### q2
tag: answerable
text: How long do I have to return shoes?
supports: 10 days

### q3
tag: refuse
text: What is the CEO's favorite color?
fluent_wrong: The CEO prefers blue.
```

Use your real questions and paths when you have them. If you do not have documents yet, start with the sample in class 02, and add your files before class 08. An answerable question whose `supports` phrase is not in the files will fail the check on purpose.

## Sample policy

Save this as `data/corpus/returns-policy.txt` if you use the sample.

```text
# Returns

Jackets can be returned within 30 days of delivery.

Shoes ship in 3 business days. Shoe returns are refused after 10 days.

# Other

The store is closed on Sundays.
```

## Defaults the classes use

These are locked so you can finish without a design detour. Each class says what you give up.

- Passages split on a heading, then on a paragraph. No overlap until a check shows a fact cut in half.
- Vectors come from `sentence-transformers`, model `all-MiniLM-L6-v2`, with embeddings normalized. The embedded string is the heading, a newline, then the passage. The model is small and local. It is weaker on specialist jargon than a larger model.
- The index is a NumPy archive of those vectors plus the passage ids. Lookup is a dot product. There is no database.
- Retrieve keeps the best 4 scores at or above `THRESHOLD = 0.30`. If the sample's 30-day passage falls below that, you lower the constant until q1 keeps it, and you write the value you used.
- The answer step does not require an API key. You write the answer from the retrieved packet, or you paste the same prompt into a model. The required words are the same either way.

## Objectives

| Class | You can do this when the class is done |
|-------|----------------------------------------|
| 01 | Explain the two moments of a run, and write a job file a later script can parse |
| 02 | Prove every document the job names is on disk |
| 03 | Turn a document into passage rows and say which question a row would cut in half |
| 04 | Embed passages and see the nearest row to a question |
| 05 | Ask "who is close?" from a saved file, in a new process |
| 06 | Return a short candidate list and drop a weak match |
| 07 | Write an answer that cites only kept passages, and refuse when the packet is insufficient |
| 08 | Score retrieval and the answer separately for every question |
| 09 | Change one knob, predict which question flips, and compare the two check files |

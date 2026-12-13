---
title: What RAG is
stage: 1. Job
voice: en-US-AndrewNeural
rate: "-8%"
video: 01-what-is-rag.mp4
audio: 01-what-is-rag.mp3
---

# What RAG is

Watch [01-what-is-rag.mp4](01-what-is-rag.mp4). The frames below are the diagrams in that video, and the words under each diagram are the narration. Still images are in [01-what-is-rag-slides](01-what-is-rag-slides/).

## Study

RAG (retrieval-augmented generation) puts a lookup in front of a language model. The model writes the next words from patterns it learned in training. Your files stay unread until their text is placed in the prompt. RAG retrieves a few passages, puts that packet in the prompt, and the model writes from the packet. Picture an analyst who may use only the extract you handed them.

The index can hold private documents and documents that changed yesterday. You update the index. You do not retrain the model. A citation points at the source row. When the answer is wrong, the failure sits in one of two places: the right row never arrived, or the right row arrived and the written answer left it.

```text
Index, once:     documents → passages → vectors → index
Question, live:  question → vector → nearest passages → prompt → answer
```

| Piece | In data terms |
|---|---|
| Passage | One row in the evidence table. Its size is the grain. A coarse row mixes facts. A fine row splits one fact across rows with no join key. |
| Embedding | A numeric feature vector with unnamed columns. Texts the embedding model treats as similar land near each other. |
| Vector index | Answers "who is close?" A key index answers "where is this id?" |
| Top-k | A `LIMIT`. It caps how many rows come back. It does not prove they are relevant. |
| Context window | The memory budget of one call. This is why you pass a few passages instead of the whole corpus. |
| Prompt instruction | Use only this packet, and say when the answer is not in it. |
| Generation | Pattern completion. Retrieval changed which evidence the model can see. |
| Hallucination | A fluent sentence with no source row. |

Closeness means the embedding model treats two texts as similar. It means the passage answers the question only when your checks say so. A weak instruction, or a passage that mixes topics, and the model will improvise a fact.

Leave a second keyword index, a reranker, temperature, a service, and a user interface for later. Temperature only changes how far sampling wanders. It does not make a claim true.

## Frames

The running example is a store policy. One sentence in it says: "Jackets can be returned within 30 days of delivery." The question is: "How long do I have to return a coat?"

### What this class is

```visual
kind: title
kicker: Class 01
title: What RAG is
subtitle: A lookup, then the writing
```

This is the introduction to retrieval augmented generation, before any code. The example is a store policy, and one question about returning a coat.

### The model and your files

```visual
kind: split
left_title: The model
left_body: Writes the next words from patterns it learned in training.
right_title: Your files
right_body: Stay unread until you place their text in the prompt.
note: A private or newer fact can still come out as a fluent sentence.
```

A large language model writes the next words from patterns it learned in training. Your files stay unread, unless you put their text into the prompt. If the fact is private, or newer than the training, the model can still write a fluent sentence.

### Hallucination

```visual
kind: callout
label: Hallucination
text: A fluent sentence with no source row
```

A fluent sentence with no source row is a hallucination. Nobody can open the policy and find the sentence the model just wrote.

### What RAG adds

```visual
kind: flow
steps: Retrieve passages | Place them in the prompt | The model writes | The answer cites a passage
```

Retrieval augmented generation, called RAG, adds a lookup in front of that writing. You retrieve a few passages from your own documents. You place those passages in the prompt. The model writes the answer from that packet.

### The analyst

```visual
kind: split
left_title: You hand over an extract
left_body: Only the passages that were retrieved. For the coat question, that packet should contain the 30-day rule.
right_title: The analyst
right_body: May use only those rows, and must say when the answer is not in the packet.
```

Picture an analyst who may use only the extract you handed them.

### Two moments

```visual
kind: split
left_title: Index, once
left_body: documents, then passages, then vectors, then the index
right_title: Question, live
right_body: question, then vector, then nearest passages, then the prompt, then the answer
```

There are two moments, and they happen at different times.

### The grain of a passage

```visual
kind: split
tone: warn
left_title: Coarse row
left_body: One passage contains both "Jackets can be returned within 30 days" and "Shoes ship in 3 business days."
right_title: Fine row
right_body: The jacket rule is cut in half. One passage ends at "returned within" and the next begins "30 days of delivery."
note: A passage is one row in the evidence table. Its size is the grain.
```

The first moment builds the index. You take documents and split them into passages. A passage is one row in your evidence table. The size of that row is the grain. A coarse row mixes several facts. A fine row splits one fact across rows, with no join key.

### Embeddings

```visual
kind: space
near_a: How long do I have to return a coat?
near_b: Jackets can be returned within 30 days
far: Return on investment for the coat line
caption: Closeness means the embedding model treats the texts as similar. The columns have no names.
```

Each passage becomes an embedding. An embedding is a numeric feature vector. The columns have no names. Texts that the embedding model treats as similar land near each other. "Return a coat" lands near the 30-day rule. "Return on investment" shares the word return, and stays far.

### Two kinds of index

```visual
kind: split
left_title: Vector index
left_body: Who is close to this question?
right_title: Key index
right_body: Where is this id?
```

Those vectors go into an index. That index answers who is close. A normal index answers where is this key.

### Ask, then retrieve

```visual
kind: flow
steps: Embed the question | Nearest passages | Keep top K | Weak match stays out
```

The second moment is the question. You embed the question with the same model. You ask the index for the nearest passages.

### Top K

```visual
kind: callout
label: Top K
text: A LIMIT, not proof that the rows answer the question
```

Top K is only a limit, like a limit clause in SQL. It does not prove those rows are relevant. The shoe-shipping sentence can be inside the limit and still be the wrong fact.

### The prompt

```visual
kind: flow
steps: Retrieved passages | Instruction | Model writes | Pattern completion
note: The instruction is use only this packet, and say when the answer is not in it.
```

You put the passages into the prompt, with an instruction. The instruction says: use only this packet, and say when the answer is not in it. Then the model generates the reply. Generation is still pattern completion. Retrieval is what changed the evidence the model can see.

### The context window

```visual
kind: budget
label: Context window
fits: 30-day rule | shipping rule
overflow: the whole policy manual
```

The prompt can only hold so much text. That limit is the context window. It is a memory budget, not a quality setting. This is why you retrieve a few passages instead of pasting the whole corpus.

### Why the split matters

```visual
kind: cards
items: Private documents = they live in the index | Fresh documents = update the index, not the model | Citation = open the source row
```

This split is why RAG matters. You answer from private documents, and from documents that changed yesterday, because you update the index, not the model. You can cite the passage, so a person can open the source row.

### Two ways to fail

```visual
kind: split
tone: warn
left_title: The right row never arrived
left_body: The retrieved passage is about shoe shipping. The 30-day jacket rule is missing.
right_title: The row arrived, the answer left it
right_body: The 30-day passage is in the packet. The written answer says 14 days.
```

When it fails, you can see which half failed. Either the right row never arrived. Or the right row arrived, and the written answer still left it.

### Similarity is not an answer

```visual
kind: callout
label: Warning
text: Closeness is the embedding model's idea of similar. It is not proof.
```

Two warnings, before you touch code. Similarity is not truth. The embedding model was trained to place paraphrases near each other. It was not trained on your corpus, and closeness does not mean the passage answers the question.

### The model can ignore the packet

```visual
kind: callout
label: Warning
text: A weak instruction, or a noisy passage, and the model improvises a fact
```

The model can still ignore the packet. A weak instruction, or a noisy passage that mixes topics, and it will improvise a fact.

### Leave these for later

```visual
kind: cards
items: Keyword index = a second candidate list | Reranker = a slower score on a short list | Temperature = how far sampling wanders | Service and interface = not this class
```

Leave these for later: a keyword index beside the vector index, a second ranker on a short list, temperature, a service, and a user interface. Temperature does not make a claim true.

### The first piece of the run

```visual
kind: list
items: data/job.md | Five real questions, tagged answerable or refuse | Document paths the answer may use
```

The first piece of the project is the job the run will load. Create data/job.md. Put five questions a real person will ask in it. Tag each one answerable or refuse. Name the documents they are allowed to trust, as paths you will put in the corpus next. For one question, write a sentence that sounds right and is not in those documents, and tag that question refuse. Every later step reads this file. The next class starts when the file is in the repo, and that class only reads the documents.

## Check

A reply is fluent and wrong, and the documents really do contain the answer. Which half do you inspect first, the retrieved rows or the written sentences, and what would you look at there?

## Exercise

Create `data/job.md` using the field names in [the learning plan](learning-plan.md). This is step 1 of the run. Include who asks, what a bad answer costs, the document paths, and five questions tagged `answerable` or `refuse`. Each answerable question needs a `supports` phrase that really appears in one of those files. One refuse question needs a `fluent_wrong` sentence that is not in those files.

The next class is the corpus, and it only runs after this file exists.

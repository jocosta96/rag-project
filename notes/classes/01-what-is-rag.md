---
title: What RAG is
stage: before the build
voice: en-US-AndrewNeural
rate: "-8%"
audio: 01-what-is-rag.mp3
---

# What RAG is

Replay [01-what-is-rag.mp3](01-what-is-rag.mp3) while you read this. The recording is the Spoken section.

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

## Spoken

This is the introduction to retrieval augmented generation, before any code.

A large language model writes the next words from patterns it learned in training. Your files stay unread, unless you put their text into the prompt. If the fact is private, or newer than the training, the model can still write a fluent sentence. A fluent sentence with no source row is a hallucination.

Retrieval augmented generation, called RAG, adds a lookup in front of that writing. You retrieve a few passages from your own documents. You place those passages in the prompt. The model writes the answer from that packet. Picture an analyst who may use only the extract you handed them.

There are two moments, and they happen at different times.

The first moment builds the index. You take documents and split them into passages. A passage is one row in your evidence table. The size of that row is the grain. A coarse row mixes several facts. A fine row splits one fact across rows, with no join key. Each passage becomes an embedding. An embedding is a numeric feature vector. The columns have no names. Texts that the embedding model treats as similar land near each other. Those vectors go into an index. That index answers who is close. A normal index answers where is this key.

The second moment is the question. You embed the question with the same model. You ask the index for the nearest passages. Top K is only a limit, like a limit clause in SQL. It does not prove those rows are relevant. You put the passages into the prompt, with an instruction. The instruction says: use only this packet, and say when the answer is not in it. Then the model generates the reply. Generation is still pattern completion. Retrieval is what changed the evidence the model can see.

The prompt can only hold so much text. That limit is the context window. It is a memory budget, not a quality setting. This is why you retrieve a few passages instead of pasting the whole corpus.

This split is why RAG matters. You answer from private documents, and from documents that changed yesterday, because you update the index, not the model. You can cite the passage, so a person can open the source row. When it fails, you can see which half failed. Either the right row never arrived. Or the right row arrived, and the written answer still left it.

Two warnings, before you touch code. Similarity is not truth. The embedding model was trained to place paraphrases near each other. It was not trained on your corpus, and closeness does not mean the passage answers the question. The model can still ignore the packet. A weak instruction, or a noisy passage that mixes topics, and it will improvise a fact.

Leave these for later: a keyword index beside the vector index, a second ranker on a short list, temperature, a service, and a user interface.

What you need now is the job, not the pipeline. Write five questions a real person will ask. Name the documents they are allowed to trust. For one question, write a sentence that sounds right, and is not in those documents. That sentence is the failure this system has to catch. Bring those back, and the next decision is the grain of a passage.

## Check

A reply is fluent and wrong, and the documents really do contain the answer. Which half do you inspect first, the retrieved rows or the written sentences, and what would you look at there?

## Exercise

Write five questions a real person will ask. Name the documents they are allowed to trust. For one question, write a sentence that sounds right and is not in those documents.

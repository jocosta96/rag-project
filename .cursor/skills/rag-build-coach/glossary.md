# Glossary

Use one entry at a time, then go back to the learner's example. The right-hand column is the mapping, not a definition to recite.

| Term | Say it this way |
|------|-----------------|
| Token | A piece of text the model counts. Roughly three quarters of an English word. It is a budget unit, like bytes. |
| Context window | The largest packet one call can read. A memory limit, not a quality setting. |
| Embedding | A numeric vector for a text. Closeness means "this embedding model treats them as similar." The columns have no names. |
| Vector index | An index that answers "who is near this vector?" A key lookup answers "where is this id?" |
| Chunk / passage | The row you store and later retrieve. The grain of the evidence table. |
| Top-k | How many nearest rows you keep. A `LIMIT`. It does not check that they are actually relevant. |
| Keyword search | Match on terms, like a search index. It misses paraphrases and hits shared words that are off-topic. |
| Hybrid search | Two candidate lists, keyword and vector, merged. Each list fails on different queries. |
| Reranker | A slower scorer run only on a short candidate list. A second-stage ranker. |
| Grounding | Each claim is supported by a retrieved passage. The analyst may use only rows in the extract. |
| Citation | The passage id attached to a claim, so you can open the source row. |
| Hallucination | A fluent statement with no supporting passage. Pattern completion, not a lookup. |
| Temperature | How far the sampler wanders from the most likely next token. Lower is more repeatable. It does not make a claim true. |
| RAG | Retrieve passages, then generate an answer conditioned on those passages. Retrieval picks the rows. Generation writes from them. |

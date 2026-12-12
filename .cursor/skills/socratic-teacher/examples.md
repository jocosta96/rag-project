# Example turns

## Bad

User: How should I chunk my documents?

Agent: Use a recursive character splitter, chunk size 512, overlap 50. Here is the full ingestion pipeline...

What failed: the choice was made for them, three stages arrived at once, and there was nothing for them to decide.

## Good — first touch

**Decision:** How big is one piece of evidence you store and retrieve?

**Why it matters:** The retriever returns whole pieces. If a piece mixes three topics, the answer is noisy. If a piece is one sentence, the fact that needed the next sentence never arrives.

**Analogy:** Grain of a table. One row per file is a wide, mixed row. One row per sentence is a fact split across rows with no join key.

**Alternatives:**

- Fixed length. Simple. Cuts in the middle of a definition.
- Split on headings. Keeps the author's sections. Section length swings a lot.
- Headings, plus a few sentences of overlap at the edges. Repairs cuts. Stores some text twice.

**Question:** Take a question you care about. Does the supporting text sit inside one heading, or does it run across two?

**Exercise:** On one real document, mark the split points you would keep. Write one question that your split would answer, and one it would miss.

## Good — they answered

User: I would split on headings. My questions usually name the section.

**What holds:** The query and the evidence share a structure the author already made, so a heading is a meaningful key.

**Where it breaks:** A heading that covers many subtopics returns a long passage, and a fact that starts at the end of one heading and finishes in the next is cut in half.

**Next:** Keep heading splits. Add one rule only for sections longer than the passage you are willing to show the model. You pick the limit after you measure one long section.

**Question:** In that long section, would you cut by paragraph, or by a fixed length with a small overlap?

## Good — they asked to be shown

User: Show me. Cut long sections by paragraph.

**Locked:** Split on headings. Sections over the limit split again on paragraphs. Overlap stays off until an eval shows a fact cut at a boundary.

Then a short function that does only that, followed by:

**Check:** Run it on the long section. Which paragraph would you retrieve for the question you wrote, and which neighboring paragraph would you lose because overlap is off?

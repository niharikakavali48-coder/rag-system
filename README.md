# RAG System: Question Answering over Your Own Documents

A from-scratch Retrieval-Augmented Generation pipeline: documents are chunked, embedded and stored in a **Chroma** vector database. At question time the most relevant chunks are retrieved and injected into the LLM prompt, so answers are grounded in the documents instead of the model's training data.

## The document set

`data/` contains a 7-file internal handbook (~7,000 words, ~14 pages) for **Zephyrine Labs**, a *fictional* sensor company: company overview, leave and benefits policy, security and incident policy, product guide, engineering handbook, customer support playbook and finance policy.

The company is invented on purpose. No LLM has seen these documents, so any correct answer about them *must* come from retrieval. That makes the with-RAG vs. without-RAG comparison a fair test.

## Architecture

```
data/*.md -> chunker.py -> Chroma (embeddings) -> retrieve top-k -> prompt -> LLM -> grounded answer
              ingest.py                              rag.py
```

| File | Purpose |
|---|---|
| `chunker.py` | Sentence-aware chunking with overlap |
| `ingest.py` | Loads docs, chunks, embeds and stores them in Chroma (`chroma_db/`) |
| `rag.py` | `retrieve()`, `answer_with_rag()`, `answer_without_rag()` |
| `compare.py` | Runs the with/without-RAG comparison and writes `comparison_results.md` |

### Design choices

- **Chunking:** ~380 tokens per chunk (token count estimated as words x 1.3), ~80 tokens of overlap, never splitting mid-sentence, bullet or table row. Heading lines are kept inside the chunk text so the embedding carries the topic. Result: 26 chunks, between 322 and 622 tokens each.
- **Embeddings:** Chroma's default local model, `all-MiniLM-L6-v2` (free, no signup; it is downloaded on first run).
- **Vector store:** Chroma `PersistentClient` with cosine distance.
- **Retrieval:** hybrid. The top 12 chunks by cosine similarity are reranked with `0.7 * similarity + 0.3 * keyword overlap`, and the top 4 are kept. The keyword part rescues exact terms (e.g. "Heron pause") that dense embeddings can blur. Retrieval is printed (source, heading, similarity, score) before generation so it can be inspected.
- **Generation:** an Anthropic Claude model (`claude-sonnet-5-5` by default, override with `RAG_MODEL`). The system prompt tells the model to answer *only* from the context and to say "I don't know" otherwise.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here     # Windows PowerShell: $env:ANTHROPIC_API_KEY="..."
```

## Run

```bash
python ingest.py --inspect     # chunk, embed and store; prints sample chunks
python rag.py "How many unused leave days can I carry over?"   # retrieval + answer
python compare.py              # with vs. without RAG -> comparison_results.md
```

Without an API key, `rag.py` still runs retrieval and prints the prompt that would be sent, so you can check retrieval on its own.

## With RAG vs. without RAG

> Run `python compare.py` and paste the contents of `comparison_results.md` here, or at least one question. Template:

**Question:** How many unused leave days can be carried over at Zephyrine Labs, and by when must they be used?

- **Without RAG:** *(paste the plain-LLM answer. Expected: a generic answer or "I don't have information about this company".)*
- **With RAG:** *(paste the grounded answer. Expected: up to 8 days, to be used by 31 March, citing `02_leave_and_benefits_policy.md`.)*
- **Retrieved chunks:** *(paste the top sources and similarity scores)*

**Why it matters:** the plain model cannot know Zephyrine Labs' carry-over rule. The RAG system retrieves the leave-policy chunk that contains it and answers correctly.

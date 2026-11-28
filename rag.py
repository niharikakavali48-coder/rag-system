"""Retrieval + generation.

retrieve(question)        -> top-k relevant chunks from Chroma
answer_with_rag(q)        -> LLM answer grounded in retrieved chunks
answer_without_rag(q)     -> plain LLM call, no retrieval (the baseline)

Set ANTHROPIC_API_KEY to enable generation. Without a key, the functions
return the assembled prompt so you can still inspect the pipeline.
"""
import os
import re
import sys

from ingest import get_collection

TOP_K = 4
MODEL = os.environ.get("RAG_MODEL", "claude-sonnet-5-5")

SYSTEM_RAG = (
    "You answer questions using ONLY the context excerpts provided. "
    "If the context does not contain the answer, say you don't know based on the "
    "provided documents. Be concise and mention which document the answer came from."
)


STOP = {"the", "a", "an", "of", "to", "is", "are", "and", "or", "in", "on", "at", "for", "what",
        "how", "much", "many", "do", "does", "can", "be", "by", "when", "who", "which", "per",
        "get", "it", "i", "we", "with", "that", "this", "must", "long"}


def _terms(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9\-]+", text.lower()) if w not in STOP and len(w) > 1}


def retrieve(question: str, k: int = TOP_K, candidates: int = 12) -> list[dict]:
    """Hybrid retrieval: take the top `candidates` chunks by vector similarity,
    then rerank by 0.7 * similarity + 0.3 * share of question keywords that
    appear in the chunk. The keyword part rescues exact names/terms (e.g.
    "Heron pause") that dense embeddings can blur."""
    col = get_collection()
    n = min(candidates, col.count())
    res = col.query(query_texts=[question], n_results=n)
    q_terms = _terms(question)
    out = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        sim = 1 - dist
        overlap = len(q_terms & _terms(doc)) / max(len(q_terms), 1)
        out.append({"text": doc, "source": meta["source"], "heading": meta["heading"],
                    "similarity": round(sim, 3), "keyword_overlap": round(overlap, 2),
                    "score": round(0.7 * sim + 0.3 * overlap, 3)})
    out.sort(key=lambda c: c["score"], reverse=True)
    return out[:k]


def build_prompt(question: str, chunks: list[dict]) -> str:
    context = "\n\n".join(
        f"[Source {i+1}: {c['source']} - {c['heading']}]\n{c['text']}" for i, c in enumerate(chunks)
    )
    return f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"


def _llm(system: str, user: str) -> str:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return "(No ANTHROPIC_API_KEY set. Prompt that would be sent:)\n\n" + user
    import anthropic

    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=MODEL, max_tokens=400, system=system,
        messages=[{"role": "user", "content": user}],
    )
    return msg.content[0].text.strip()


def answer_with_rag(question: str) -> tuple[str, list[dict]]:
    chunks = retrieve(question)
    return _llm(SYSTEM_RAG, build_prompt(question, chunks)), chunks


def answer_without_rag(question: str) -> str:
    return _llm("You are a helpful assistant. Answer concisely.", question)


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "How many days of annual leave can I carry over?"
    answer, chunks = answer_with_rag(q)
    print("QUESTION:", q)
    print("\nRETRIEVED CHUNKS:")
    for c in chunks:
        print(f"  - {c['source']} | {c['heading']} | similarity={c['similarity']} | score={c['score']}")
    print("\nANSWER:\n" + answer)

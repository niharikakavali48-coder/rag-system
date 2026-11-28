"""Demonstrate WITH RAG vs WITHOUT RAG on questions only the documents can answer.

Run:  python compare.py          (writes comparison_results.md)
"""
from rag import answer_with_rag, answer_without_rag

# Each question can only be answered from the Zephyrine Labs documents.
QUESTIONS = [
    ("How many unused leave days can be carried over at Zephyrine Labs, and by when must they be used?", "8 days, by 31 March"),
    ("What is the Heron pause and when does the Incident Captain call it?", "2-minute silence at the 45-minute mark of a Sev-1"),
    ("What is the rated battery life of the Aurora-7 sensor at the default reporting interval?", "412 days at 10-minute interval"),
    ("How much do on-call engineers at Zephyrine Labs get paid per week of primary duty?", "150 euros"),
]


def main():
    lines = ["# With RAG vs. Without RAG\n"]
    for q, expected in QUESTIONS:
        rag_answer, chunks = answer_with_rag(q)
        plain_answer = answer_without_rag(q)
        lines += [
            f"## Q: {q}\n",
            f"**Ground truth (from docs):** {expected}\n",
            "**Top retrieved chunks:** " + "; ".join(f"{c['source']} / {c['heading']} ({c['similarity']})" for c in chunks[:3]) + "\n",
            f"**Without RAG:**\n\n> {plain_answer}\n",
            f"**With RAG:**\n\n> {rag_answer}\n",
            "---\n",
        ]
        print(f"Done: {q[:60]}...")
    with open("comparison_results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Wrote comparison_results.md")


if __name__ == "__main__":
    main()

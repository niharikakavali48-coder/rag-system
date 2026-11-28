"""Load documents from ./data, chunk them, embed them and store in Chroma.

Usage:
    python ingest.py            # (re)build the vector store
    python ingest.py --inspect  # also print a few chunks for manual checking
"""
import argparse
import pathlib

import chromadb

from chunker import chunk_document, est_tokens

DATA_DIR = pathlib.Path("data")
DB_DIR = "chroma_db"
COLLECTION = "zephyrine_docs"


def get_collection(reset: bool = False):
    client = chromadb.PersistentClient(path=DB_DIR)
    if reset:
        try:
            client.delete_collection(COLLECTION)
        except Exception:
            pass
    # cosine distance suits sentence-embedding models
    # (Chroma's default embedder is all-MiniLM-L6-v2, run locally)
    return client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inspect", action="store_true", help="print sample chunks")
    args = ap.parse_args()

    files = sorted(list(DATA_DIR.glob("*.md")) + list(DATA_DIR.glob("*.txt")))
    if not files:
        raise SystemExit("No documents found in ./data")

    all_chunks = []
    total_words = 0
    for f in files:
        text = f.read_text(encoding="utf-8")
        total_words += len(text.split())
        chunks = chunk_document(text, f.name)
        print(f"{f.name}: {len(text.split())} words -> {len(chunks)} chunks")
        all_chunks.extend(chunks)

    print(f"\nTotal: {len(files)} files, {total_words} words (~{total_words // 500} pages), "
          f"{len(all_chunks)} chunks")
    sizes = [est_tokens(c.text) for c in all_chunks]
    print(f"Chunk size (est. tokens): min={min(sizes)} avg={sum(sizes)//len(sizes)} max={max(sizes)}")

    if args.inspect:
        for c in all_chunks[3:6]:
            print("\n" + "-" * 70)
            print(f"{c.source} / chunk {c.index} / ~{est_tokens(c.text)} tokens")
            print(c.text)

    col = get_collection(reset=True)
    col.add(
        ids=[f"{c.source}::{c.index}" for c in all_chunks],
        documents=[c.text for c in all_chunks],
        metadatas=[{"source": c.source, "heading": c.heading, "index": c.index} for c in all_chunks],
    )
    print(f"\nStored {col.count()} chunks in Chroma at ./{DB_DIR}")


if __name__ == "__main__":
    main()

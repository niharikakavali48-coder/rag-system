"""Sentence-aware chunking with overlap.

Token counts are approximated as words * 1.3 so we need no tokenizer
dependency. Target ~380 tokens per chunk (hard cap ~700) with ~80 tokens
of overlap between consecutive chunks.

Design choices:
  * Chunks never cut a sentence (or a bullet / table row) in half.
  * Chunks may span several short sections of a document, so they land in
    the 300-800 token range instead of one tiny chunk per heading.
  * Heading markers ("## Heading") are kept inside the chunk text whenever
    the section changes, so the embedding still sees the topic.
  * A too-small final chunk is merged into the previous one.
"""
import re
from dataclasses import dataclass

TOKENS_PER_WORD = 1.3
CHUNK_TOKENS = 380      # start a new chunk once adding a unit would pass this
MAX_TOKENS = 700        # hard cap
OVERLAP_TOKENS = 80
MIN_TAIL_TOKENS = 300   # merge a smaller final chunk into the previous one


@dataclass
class Chunk:
    text: str
    source: str
    heading: str
    index: int


def est_tokens(text: str) -> int:
    return int(len(text.split()) * TOKENS_PER_WORD)


def split_units(body: str) -> list[str]:
    """Split a section body into sentences / bullets / table rows."""
    units = []
    for line in body.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith(("-", "*", "|")) or re.match(r"^\d+\.", line):
            units.append(line)
        else:
            units.extend(s.strip() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip())
    return units


def flatten(markdown: str) -> list[tuple[str, str]]:
    """Return [(heading, unit)] for the whole document, in order."""
    out, heading, buf = [], "Introduction", []

    def flush():
        for u in split_units("\n".join(buf)):
            out.append((heading, u))

    for line in markdown.split("\n"):
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            flush()
            heading, buf = m.group(2).strip(), []
        else:
            buf.append(line)
    flush()
    return out


def render(units: list[tuple[str, str]]) -> str:
    """Join units, inserting a heading line whenever the section changes."""
    lines, last = [], None
    for heading, unit in units:
        if heading != last:
            lines.append(f"## {heading}")
            last = heading
        lines.append(unit)
    return "\n".join(lines)


def chunk_document(text: str, source: str) -> list[Chunk]:
    units = flatten(text)
    groups: list[list[tuple[str, str]]] = []
    current: list[tuple[str, str]] = []
    cur_tokens = 0

    for h, u in units:
        t = est_tokens(u)
        if current and (cur_tokens + t > CHUNK_TOKENS):
            groups.append(current)
            # overlap: carry the tail of the previous chunk into the next
            overlap, ot = [], 0
            for item in reversed(current):
                it = est_tokens(item[1])
                if ot + it > OVERLAP_TOKENS:
                    break
                overlap.insert(0, item)
                ot += it
            current, cur_tokens = overlap, ot
        current.append((h, u))
        cur_tokens += t
    if current:
        groups.append(current)

    # merge a tiny tail into the previous chunk (skip the overlap part)
    if len(groups) > 1:
        tail_new = [x for x in groups[-1] if x not in groups[-2]]
        if est_tokens(render(groups[-1])) < MIN_TAIL_TOKENS:
            merged = groups[-2] + tail_new
            if est_tokens(render(merged)) <= MAX_TOKENS + 100:
                groups[-2:] = [merged]

    chunks = []
    for i, g in enumerate(groups):
        headings = list(dict.fromkeys(h for h, _ in g))
        chunks.append(Chunk(text=render(g), source=source,
                            heading=" / ".join(headings[:3]), index=i))
    return chunks

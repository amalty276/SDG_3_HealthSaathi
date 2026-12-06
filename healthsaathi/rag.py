"""Retrieval layer: loads the health notes in /knowledge, embeds them with Gemini,
and finds the passages closest in meaning to a user's question (FAISS)."""
import hashlib
import os
import re
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from google.genai import types

try:
    import faiss  # type: ignore
except ImportError:  # falls back to plain numpy so the app still runs
    faiss = None

EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001")
MIN_SCORE = float(os.getenv("MIN_SCORE", "0.55"))
TOP_K = 4
BATCH = 50

BASE = Path(__file__).parent
KB_DIR = BASE / "knowledge"
CACHE_DIR = BASE / ".cache"


@dataclass
class Chunk:
    title: str
    section: str
    reference: str
    text: str
    source_file: str

    def for_embedding(self) -> str:
        return f"{self.title} - {self.section}\n{self.text}"


def load_chunks(kb_dir: Path = KB_DIR):
    """Each .md file: '# Title', a 'Reference:' line, then '## Section' blocks.
    One section = one chunk."""
    chunks = []
    for path in sorted(kb_dir.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        title_m = re.search(r"^# (.+)$", raw, re.M)
        ref_m = re.search(r"^Reference:\s*(.+)$", raw, re.M)
        title = title_m.group(1).strip() if title_m else path.stem
        reference = ref_m.group(1).strip() if ref_m else path.name
        parts = re.split(r"^## ", raw, flags=re.M)[1:]
        for part in parts:
            heading, _, body = part.partition("\n")
            body = body.strip()
            if body:
                chunks.append(Chunk(title, heading.strip(), reference, body, path.name))
    return chunks


def _normalise(arr: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms[norms == 0] = 1
    return (arr / norms).astype("float32")


def _embed(client, texts, task_type):
    vectors = []
    for i in range(0, len(texts), BATCH):
        batch = texts[i:i + BATCH]
        for attempt in range(4):
            try:
                resp = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(task_type=task_type),
                )
                vectors.extend(e.values for e in resp.embeddings)
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(2 ** attempt)  # brief back-off for free-tier rate limits
    return _normalise(np.array(vectors, dtype="float32"))


class KnowledgeBase:
    def __init__(self, client):
        self.client = client
        self.chunks = load_chunks()
        if not self.chunks:
            raise RuntimeError("No health notes found in the knowledge/ folder.")
        self.matrix = self._load_or_build_vectors()
        if faiss is not None:
            self.index = faiss.IndexFlatIP(self.matrix.shape[1])  # inner product = cosine on unit vectors
            self.index.add(self.matrix)
        else:
            self.index = None

    def _load_or_build_vectors(self) -> np.ndarray:
        texts = [c.for_embedding() for c in self.chunks]
        key = hashlib.sha256((EMBED_MODEL + "\n".join(texts)).encode("utf-8")).hexdigest()[:16]
        CACHE_DIR.mkdir(exist_ok=True)
        cache_file = CACHE_DIR / f"vectors_{key}.npy"
        if cache_file.exists():
            return np.load(cache_file)
        vectors = _embed(self.client, texts, "RETRIEVAL_DOCUMENT")
        np.save(cache_file, vectors)  # saved so the free-tier quota is only used once
        return vectors

    def search(self, query: str, k: int = TOP_K, min_score: float = MIN_SCORE):
        q = _embed(self.client, [query], "RETRIEVAL_QUERY")
        k = min(k, len(self.chunks))
        if self.index is not None:
            scores, ids = self.index.search(q, k)
            pairs = zip(ids[0], scores[0])
        else:
            sims = (self.matrix @ q[0])
            top = np.argsort(-sims)[:k]
            pairs = ((i, sims[i]) for i in top)
        return [(self.chunks[int(i)], float(s)) for i, s in pairs if i >= 0 and s >= min_score]

import math
from pathlib import Path
from typing import List, Dict

DATA_DIR = Path(__file__).resolve().parents[1] / "sample_data"

def chunk_text(text: str, size: int = 800) -> List[str]:
    return [text[i:i+size] for i in range(0, len(text), size)]

def fake_embed(s: str) -> List[float]:
    buckets = [0]*16
    for i, ch in enumerate(s):
        buckets[i % 16] += ord(ch)
    norm = math.sqrt(sum(b*b for b in buckets)) or 1.0
    return [b / norm for b in buckets]

def cosine(a: List[float], b: List[float]) -> float:
    return sum(x*y for x, y in zip(a, b))

_INDEX: List[Dict] = []

def build_index():
    global _INDEX
    if _INDEX:
        return
    path = DATA_DIR / "kpi_definitions.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    for i, chunk in enumerate(chunk_text(text)):
        _INDEX.append({
            "id": f"kpi_def_{i}",
            "text": chunk,
            "vector": fake_embed(chunk),
            "source": str(path.name)
        })

def vector_search(query: str, top_k: int = 5) -> List[Dict]:
    build_index()
    qv = fake_embed(query)
    scored = [ (cosine(qv, row["vector"]), row) for row in _INDEX ]
    scored.sort(key=lambda t: t[0], reverse=True)
    return [row for _, row in scored[:top_k]]

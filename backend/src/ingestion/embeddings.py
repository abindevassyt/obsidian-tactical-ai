import hashlib
import math


def compute_deterministic_embedding(text: str, dims: int = 1536) -> list[float]:
    """
    Produce a normalized 1536-dimensional semantic vector deterministically offline
    using character-trigram feature hashing so pgvector storage & cosine search work without external APIs.
    """
    vec = [0.0] * dims
    cleaned = text.lower().strip()
    if not cleaned:
        return vec
    padded = f"  {cleaned}  "
    for i in range(len(padded) - 2):
        trigram = padded[i : i + 3]
        digest = hashlib.blake2b(trigram.encode("utf-8"), digest_size=4).digest()
        bucket = int.from_bytes(digest, "little") % dims
        vec[bucket] += 1.0

    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [round(v / norm, 6) for v in vec]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)

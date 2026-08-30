"""Naive text-similarity matcher to validate whether cross-retailer
product matching is feasible without a trained ML model yet."""

import re
import unicodedata
from difflib import SequenceMatcher

STOPWORDS = {
    "de", "la", "el", "los", "las", "con", "para", "y", "en", "un", "una",
    "por", "a",
}


def _normalize(text: str) -> str:
    text = (text or "").lower().replace("'", "").replace("’", "")
    # strip accents (bebé -> bebe, niña -> nina) so the plain [a-z0-9] token
    # regex doesn't fragment Spanish words on every tilde/eñe
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def _tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", _normalize(title))
    return {w for w in words if w not in STOPWORDS and len(w) > 1}


def similarity(a: dict, b: dict) -> float:
    tokens_a, tokens_b = _tokens(a["title"]), _tokens(b["title"])
    if not tokens_a or not tokens_b:
        return 0.0

    overlap = len(tokens_a & tokens_b) / len(tokens_a | tokens_b)
    text_ratio = SequenceMatcher(None, " ".join(sorted(tokens_a)),
                                  " ".join(sorted(tokens_b))).ratio()
    score = 0.6 * overlap + 0.4 * text_ratio

    if a.get("brand") and b.get("brand"):
        if _normalize(a["brand"]).strip() == _normalize(b["brand"]).strip():
            score = min(1.0, score + 0.15)
        else:
            score *= 0.5  # different brand -> heavily penalize

    return round(score, 4)


def find_alternatives(source: dict, candidates: list[dict],
                       min_similarity: float = 0.35, top_n: int = 5) -> list[dict]:
    scored = []
    for c in candidates:
        if c.get("id") == source.get("id") and c.get("retailer") == source.get("retailer"):
            continue
        if c.get("price") is None:
            continue
        s = similarity(source, c)
        if s >= min_similarity:
            scored.append({**c, "similarity": s})

    # collapse near-duplicate listings (e.g. color variants of the same
    # SKU family within one retailer) so the top N isn't dominated by one product
    best_per_retailer_title = {}
    for c in scored:
        key = (c["retailer"], " ".join(sorted(_tokens(c["title"]))))
        current = best_per_retailer_title.get(key)
        if current is None or c["price"] < current["price"]:
            best_per_retailer_title[key] = c

    deduped = list(best_per_retailer_title.values())
    deduped.sort(key=lambda c: (-c["similarity"], c["price"]))
    return deduped[:top_n]

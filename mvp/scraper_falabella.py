"""Falabella Peru scraper — reads the __NEXT_DATA__ JSON already embedded
in the server-rendered HTML. No headless browser needed."""

import re
from urllib.parse import quote

from common import fetch, extract_next_data, parse_price

RETAILER = "Falabella"
BASE = "https://www.falabella.com.pe/falabella-pe"

# Falabella files sportswear (Nike/Adidas polos, joggers) under "Deportes y
# aire libre", not "Moda" -- so a plain "moda" keyword match misses real
# clothing. Match on garment-type words instead of department name.
FASHION_KEYWORDS = (
    "moda", "ropa", "vestuario", "polo", "camiseta", "camisa", "pantalon",
    "jean", "vestido", "falda", "short", "casaca", "chompa", "chaqueta",
    "blusa", "calzado", "zapatilla", "zapato", "buzo", "poleron", "blazer",
    "saco", "top", "enterizo", "conjunto deportivo", "ropa deportiva",
)

# Word-boundary matching -- a plain substring check would match "top" inside
# "laptop" and misclassify electronics as fashion.
_FASHION_KEYWORD_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(kw) for kw in FASHION_KEYWORDS) + r")\b"
)


def _has_fashion_keyword(text: str | None) -> bool:
    return bool(_FASHION_KEYWORD_RE.search(text or ""))


def _price_from_list(prices: list[dict]) -> float | None:
    by_type = {p.get("type"): p for p in prices or []}
    chosen = by_type.get("internetPrice") or by_type.get("cmrPrice")
    if not chosen and prices:
        chosen = prices[0]
    if not chosen:
        return None
    value = chosen.get("price")
    value = value[0] if isinstance(value, list) else value
    return parse_price(value)


def _normalize(item: dict) -> dict:
    title = item.get("displayName") or item.get("name")
    return {
        "retailer": RETAILER,
        "title": title,
        "brand": item.get("brand"),
        "price": _price_from_list(item.get("prices")),
        "url": item.get("url"),
        "image": (item.get("mediaUrls") or [None])[0],
        "id": item.get("productId") or item.get("id"),
        # search results carry no breadcrumb/category, only a numeric
        # GSCCategoryId with no public lookup table -- fall back to
        # garment-type keywords in the title.
        "is_fashion": _has_fashion_keyword((title or "").lower()),
    }


def search(query: str, limit: int = 10, fashion_only: bool = True) -> list[dict]:
    url = f"{BASE}/search?Ntt={quote(query)}"
    data = extract_next_data(fetch(url).text)
    results = data["props"]["pageProps"].get("results") or []
    normalized = [_normalize(r) for r in results]
    if fashion_only:
        normalized = [r for r in normalized if r["is_fashion"]]
    return normalized[:limit]


def get_product(url: str) -> dict:
    data = extract_next_data(fetch(url).text)
    pd = data["props"]["pageProps"]["productData"]
    variant = (pd.get("variants") or [{}])[0]
    bread_crumb = pd.get("breadCrumb") or []
    crumb_text = " ".join((c.get("label") or "") for c in bread_crumb).lower()
    # pd["medias"] is a placeholder ("default_no_image") -- the real photos
    # live under the selected variant instead.
    medias = variant.get("medias") or []
    return {
        "retailer": RETAILER,
        "title": pd.get("name"),
        "brand": pd.get("brandName"),
        "price": _price_from_list(variant.get("prices")),
        "url": url,
        "image": medias[0].get("url") if medias else None,
        "id": pd.get("id"),
        "is_fashion": _has_fashion_keyword(crumb_text),
    }

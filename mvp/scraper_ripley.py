"""Ripley Peru scraper — reads the __NEXT_DATA__ JSON already embedded
in the server-rendered HTML. No headless browser needed."""

import re
from urllib.parse import quote

from common import fetch, extract_next_data

RETAILER = "Ripley"
BASE = "https://simple.ripley.com.pe"


# Observed category-code prefix for women's apparel (jeans, dresses).
# Ripley's search payload has no category *name*, only this numeric code,
# so this is a heuristic learned from a couple of real queries, not an
# official taxonomy mapping -- known limitation, expand as more codes surface.
FASHION_CATEGORY_PREFIXES = ("R12",)

# Fallback for codes we haven't mapped (e.g. menswear/activewear): match on
# garment-type words in the product name instead.
FASHION_KEYWORDS = (
    "polo", "camiseta", "camisa", "pantalon", "jean", "vestido", "falda",
    "short", "casaca", "chompa", "chaqueta", "blusa", "buzo", "poleron",
    "blazer", "top",
)

# Word-boundary matching -- a plain substring check would match "top" inside
# "laptop" and misclassify electronics as fashion.
_FASHION_KEYWORD_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(kw) for kw in FASHION_KEYWORDS) + r")\b"
)


def _is_fashion(item: dict) -> bool:
    code = item.get("categoryCode") or ""
    if code.startswith(FASHION_CATEGORY_PREFIXES):
        return True
    name = (item.get("name") or "").lower()
    return bool(_FASHION_KEYWORD_RE.search(name))


def _normalize(item: dict) -> dict:
    return {
        "retailer": RETAILER,
        "title": item.get("name"),
        "brand": item.get("brand"),
        "price": item.get("priceNumber"),
        # Ripley doesn't expose a direct product URL in the search payload;
        # link to the search results as a best-effort stand-in for the MVP.
        "url": f"{BASE}/search/{quote(item.get('name') or '')}",
        "image": item.get("primaryImage"),
        "id": item.get("sku"),
        "is_fashion": _is_fashion(item),
    }


def search(query: str, limit: int = 10, fashion_only: bool = True) -> list[dict]:
    url = f"{BASE}/search/{quote(query)}"
    data = extract_next_data(fetch(url).text)
    products = data["props"]["pageProps"]["findabilityProps"]["data"].get("products") or []
    normalized = [_normalize(p) for p in products]
    if fashion_only:
        normalized = [p for p in normalized if p["is_fashion"]]
    return normalized[:limit]


def _variant_price(variant: dict) -> float | None:
    price = (variant or {}).get("price") or {}
    sale = price.get("sale") or {}
    if sale.get("valueNumber"):
        return sale["valueNumber"]
    master = price.get("master") or {}
    return master.get("valueNumber")


def _product_price(product: dict) -> float | None:
    # The top-level "parentpricestock" block is unreliable (frequently null
    # even for in-stock products) -- read price straight off the variants,
    # preferring one that's actually in stock.
    variants = product.get("variants") or []
    in_stock = [v for v in variants if v.get("stock")]
    for v in in_stock or variants:
        price = _variant_price(v)
        if price is not None:
            return price
    return None


def get_product(url: str) -> dict:
    # Product pages use a different __NEXT_DATA__ shape than search results
    # (detailProps.data.product, with price/stock per variant).
    data = extract_next_data(fetch(url).text)
    product = data["props"]["pageProps"]["detailProps"]["data"]["product"]
    return {
        "retailer": RETAILER,
        "title": product.get("name"),
        "brand": product.get("brand"),
        "price": _product_price(product),
        "url": url,
        "image": product.get("thumbnail"),
        "id": product.get("parentProductID") or product.get("sku"),
        "is_fashion": _is_fashion(product),
    }

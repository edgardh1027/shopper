"""Oechsle Peru scraper — VTEX platform exposes a public JSON search API
directly (no HTML parsing needed at all, simpler than the Next.js sites)."""

from urllib.parse import quote, urlparse

from common import fetch

RETAILER = "Oechsle"
BASE = "https://www.oechsle.pe"


def _best_offer_price(item: dict) -> float | None:
    sellers = item.get("sellers") or []
    if not sellers:
        return None
    offer = sellers[0].get("commertialOffer") or {}
    return offer.get("Price")


def _is_fashion(product: dict) -> bool:
    return any(c.lower().startswith("/moda/") for c in product.get("categories") or [])


def _normalize(product: dict) -> dict:
    items = product.get("items") or []
    item = items[0] if items else {}
    images = item.get("images") or []
    return {
        "retailer": RETAILER,
        "title": product.get("productName"),
        "brand": product.get("brand"),
        "price": _best_offer_price(item),
        "url": product.get("link"),
        "image": images[0].get("imageUrl") if images else None,
        "id": product.get("productId"),
        "is_fashion": _is_fashion(product),
    }


def search(query: str, limit: int = 10, fashion_only: bool = True) -> list[dict]:
    url = f"{BASE}/api/catalog_system/pub/products/search?ft={quote(query)}"
    products = fetch(url).json()
    normalized = [_normalize(p) for p in products]
    if fashion_only:
        normalized = [p for p in normalized if p["is_fashion"]]
    return normalized[:limit]


def get_product(url: str) -> dict:
    # VTEX exposes the same catalog search API keyed by the product's URL
    # slug (the "linkText"), so a product page needs no HTML parsing either.
    slug = urlparse(url).path.strip("/")
    api_url = f"{BASE}/api/catalog_system/pub/products/search/{slug}"
    products = fetch(api_url).json()
    if not products:
        raise ValueError(f"Oechsle product not found for url: {url}")
    return _normalize(products[0])

"""Shopper MVP — validate the core hypothesis end-to-end, locally:

    1. paste a product link from Falabella, Ripley or Oechsle (moda/ropa
       only -- Shopper's scope)
    2. identify the product (scraped, no headless browser)
    3. search the same product across retailers (Falabella + Ripley + Oechsle)
    4. rank alternatives by similarity + price
    5. print the comparison (the CLI equivalent of the prototype's
       "resultados" screen)
"""

import re
import sys
from urllib.parse import urlparse

import scraper_falabella as falabella
import scraper_ripley as ripley
import scraper_oechsle as oechsle
from matcher import find_alternatives, _tokens, _normalize


JUNK_TOKENS = {"by", "with", "para", "the"}

SOURCE_SCRAPERS = {
    "falabella.com.pe": falabella,
    "ripley.com.pe": ripley,
    "oechsle.pe": oechsle,
}


def scraper_for(url: str):
    host = urlparse(url).netloc.lower()
    for domain, scraper in SOURCE_SCRAPERS.items():
        if host == domain or host.endswith(f".{domain}"):
            return scraper
    raise ValueError(f"Retailer no soportado para la URL: {url}")


def build_query(product: dict, max_tokens: int = 6) -> str:
    ordered_tokens = [t for t in _tokens(product["title"]) if t not in JUNK_TOKENS]
    # keep original title order (a set loses it) and prefer tokens that carry
    # a model number (contain a digit) since those disambiguate best
    title_tokens = [t for t in re.findall(r"[a-z0-9]+", _normalize(product["title"]))
                    if t in ordered_tokens]
    seen = []
    for t in title_tokens:
        if t not in seen:
            seen.append(t)
    seen.sort(key=lambda t: not any(c.isdigit() for c in t))  # model numbers first

    brand = _normalize(product.get("brand") or "")
    ordered = ([brand] if brand else []) + [t for t in seen if t != brand]
    return " ".join(ordered[:max_tokens])


def run(url: str) -> None:
    print(f"Identificando producto...\n  {url}\n")
    source = scraper_for(url).get_product(url)
    print(f"Producto: {source['title']}")
    print(f"Marca: {source['brand']}  |  Precio: S/ {source['price']}")
    print(f"Imagen: {source['image'] or '(sin imagen)'}\n")

    if not source["is_fashion"]:
        print("Este producto no es de moda/ropa -- fuera del alcance de Shopper.")
        return

    query = build_query(source)
    print(f"Buscando alternativas para: \"{query}\"...\n")

    candidates = (
        falabella.search(query, limit=15)
        + ripley.search(query, limit=15)
        + oechsle.search(query, limit=15)
    )
    alternatives = find_alternatives(source, candidates)

    if not alternatives:
        print("No se encontraron alternativas similares con suficiente confianza.")
        return

    print(f"{'#':<3}{'Tienda':<12}{'Precio':<12}{'Similitud':<12}Producto")
    print("-" * 90)
    best_price = min(a["price"] for a in alternatives + [source] if a.get("price"))
    for i, alt in enumerate(alternatives, start=1):
        flag = " <- MEJOR OPCION" if alt["price"] == best_price else ""
        print(
            f"{i:<3}{alt['retailer']:<12}S/ {alt['price']:<9}"
            f"{alt['similarity']*100:.0f}%{'':<8}{alt['title'][:50]}{flag}"
        )
        print(f"     {alt['url']}")
        print(f"     Imagen: {alt['image'] or '(sin imagen)'}")

    if source["price"] and best_price < source["price"]:
        print(f"\nAhorro potencial: S/ {source['price'] - best_price:.0f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python main.py <url-producto-falabella|ripley|oechsle>")
        sys.exit(1)
    run(sys.argv[1])

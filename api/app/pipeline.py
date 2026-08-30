"""Adapts mvp/main.py::run into a background job that reports progress.

mvp/ is a plain script directory (its modules use bare imports like
`import scraper_falabella`, not package-relative ones), so it's imported
here by adding mvp/ itself to sys.path -- the same way it resolves when run
directly as a CLI (`python mvp/main.py <url>`). This keeps mvp/ completely
untouched (aside from the scraper_for rename already done for reuse).
"""

import sys
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

MVP_DIR = Path(__file__).resolve().parents[2] / "mvp"
if str(MVP_DIR) not in sys.path:
    sys.path.insert(0, str(MVP_DIR))

import main as mvp_main  # noqa: E402  (mvp/main.py, resolved via sys.path above)

from .jobs import update_job

RETAILERS = (mvp_main.falabella, mvp_main.ripley, mvp_main.oechsle)


def run_pipeline(job_id: str, url: str) -> None:
    try:
        update_job(job_id, status="identifying", progress=15)
        source = mvp_main.scraper_for(url).get_product(url)

        if not source.get("is_fashion"):
            update_job(job_id, status="not_fashion", progress=100, source=source)
            return

        update_job(job_id, status="searching", progress=30, source=source)
        query = mvp_main.build_query(source)

        candidates = []
        completed = 0
        with ThreadPoolExecutor(max_workers=len(RETAILERS)) as executor:
            futures = {executor.submit(r.search, query, 15): r for r in RETAILERS}
            for future in as_completed(futures):
                try:
                    candidates.extend(future.result())
                except Exception:
                    # one retailer failing (timeout, site change) shouldn't
                    # sink the whole comparison if the others succeed
                    traceback.print_exc()
                completed += 1
                update_job(job_id, progress=30 + int(60 * completed / len(RETAILERS)))

        update_job(job_id, status="matching", progress=90)
        alternatives = mvp_main.find_alternatives(source, candidates)

        if not alternatives:
            update_job(job_id, status="no_matches", progress=100, source=source)
            return

        best_price = min(
            a["price"] for a in alternatives + [source] if a.get("price") is not None
        )
        savings = (
            source["price"] - best_price
            if source.get("price") and best_price < source["price"]
            else None
        )
        update_job(
            job_id,
            status="done",
            progress=100,
            source=source,
            alternatives=alternatives,
            best_price=best_price,
            savings=savings,
        )
    except Exception:
        traceback.print_exc()
        update_job(
            job_id,
            status="error",
            progress=100,
            error_code="scrape_failed",
            error_message="No se pudo procesar el producto. Intenta nuevamente.",
        )

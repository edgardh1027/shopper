# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Shopper is a fashion price-comparison + Virtual Try-On product. The full product vision
lives in `Shopper plataforma online.md` (Spanish) — read it before making product-scope
decisions. `prototype.jpeg` is the UI mockup for the full app (search → analyzing →
results with alternatives → virtual try-on).

**Current state:** the Etapa 1 comparator flow (prototype screens 1-3: paste link →
analyzing → results) is implemented end-to-end as a real web app:
- `mvp/` — the original scraping/matching engine (Python), still used as-is by both the CLI
  and the API. Treat this as the validated core; changes here should stay conservative.
- `api/` — FastAPI service wrapping `mvp/` behind an HTTP API with background jobs.
- `web/` — React (Vite + Tailwind v4) SPA that drives the search → analyzing → results flow.

**Virtual Try-On is explicitly NOT implemented** — no AI provider has been chosen yet. The
UI shows a disabled "Próximamente" button (`web/src/components/TryOnButton.jsx`); do not
wire it up without an explicit product decision on which image-generation provider to use.
Free-text search (describing the garment instead of pasting a link) is also out of scope —
only "paste a link" is implemented.

`nextdata.json` is a captured sample of Falabella's `__NEXT_DATA__` payload (from a laptop
product page, not fashion) kept as a structural reference for that JSON shape — it's a
fixture/reference file, not app data.

## Running things

**CLI (original validation harness, still works standalone):**
```bash
cd mvp
pip install -r requirements.txt
python main.py <falabella|ripley|oechsle-product-url>
```

**API (FastAPI):**
```bash
cd D:\proyectos\shopper       # must run from repo root so `import main` resolves mvp/
python -m venv api\.venv
api\.venv\Scripts\activate
pip install -r api\requirements.txt -r mvp\requirements.txt
uvicorn api.app.main:app --reload --port 8000
```

**Frontend (Vite dev server):**
```bash
cd web
npm install
npm run dev   # http://localhost:5173 ; API base URL comes from web/.env (VITE_API_URL)
```

There are no automated tests or lint config in this repo yet — verification is manual
(curl the API, use the UI, or run the CLI) against real retailer URLs.

## Deploying

Chosen for this validation stage (low traffic, free tiers, no infra to babysit):
- **API → Render** (`render.yaml` blueprint at repo root). Free plan spins the service down
  after 15 min idle (30-60s cold start on the next request) — acceptable for a couple of
  people testing, not for real users. Set `ALLOWED_ORIGINS` in the Render dashboard to the
  deployed frontend's origin (comma-separated if there's more than one, e.g. a Pages preview
  URL + the production one) — `api/app/main.py` reads it from that env var and falls back to
  `http://localhost:5173` if unset.
- **Frontend → Cloudflare** (Workers w/ static assets — Cloudflare's dashboard now routes
  new "Pages"-style deploys through the unified Workers flow, using `wrangler deploy`
  instead of a separate build-output-directory config). `web/wrangler.jsonc` declares
  `./dist` as the static assets directory with SPA fallback; `wrangler` is a devDependency
  so `npx wrangler deploy` resolves without a global install. In the Cloudflare dashboard,
  set **Path** to `web` (monorepo subfolder) and add `VITE_API_URL` as a build environment
  variable pointing at the Render API's public URL (Vite bakes it in at build time — see
  `web/.env.example` for the variable name/shape). Chosen over Vercel because Vercel's free
  Hobby tier disallows commercial use; Cloudflare's free tier doesn't have that restriction
  and has no bandwidth cap.
- Both `web/.env` and `.env` are gitignored on purpose — deploy-specific values (the actual
  Render/Pages URLs) shouldn't be hardcoded into the repo; they're set as env vars on each
  platform instead.

## Architecture

### Engine (`mvp/`)

**Pipeline (`mvp/main.py`):** `scraper_for(url)` routes by domain
(falabella.com.pe / ripley.com.pe / oechsle.pe) to the matching scraper's `get_product()` →
`build_query()` builds a search string from the source's title/brand → fan out `search()`
to all three retailer scrapers → `matcher.find_alternatives()` scores and ranks → CLI prints
top 5. `scraper_for` is public (no leading underscore) specifically because `api/` imports
and reuses it — don't re-privatize it.

`build_query()` tokenizes the source title, drops junk stopwords, and sorts tokens so ones
containing a digit (model numbers) come first — model numbers disambiguate a search far
better than generic garment words.

**Scraper contract (`mvp/scraper_falabella.py`, `scraper_ripley.py`, `scraper_oechsle.py`):**
each module exposes `search(query, limit, fashion_only=True) -> list[dict]` **and**
`get_product(url: str) -> dict` (all three support being the pasted source link, not just
Falabella). Both return items normalized to the same shape:

```
{retailer, title, brand, price, url, image, id, is_fashion}
```

Falabella and Ripley are Next.js sites scraped by pulling `__NEXT_DATA__` out of
server-rendered HTML (`common.extract_next_data`); note their product-page JSON shape is
**different** from their search-results JSON shape (e.g. Ripley's product page nests data
under `detailProps.data.product` with per-variant pricing, vs. a flat product list for
search) — don't assume one shape covers both. Oechsle runs on VTEX and has a public JSON
search API instead of HTML parsing, and the *same* endpoint (search-by-slug) doubles as its
`get_product()`.

Each retailer has its own `is_fashion` heuristic since none of the three expose a clean,
queryable category name for apparel:
- Falabella: word-boundary keyword match against garment-type words in the
  title/breadcrumb (sportswear is filed under "Deportes", not "Moda", so a literal "moda"
  match would miss it). **Must be word-boundary, not substring** — an earlier plain
  `kw in text` check misclassified electronics as fashion because `"top"` (a valid garment
  keyword) matches inside `"laptop"`. Both Falabella and Ripley now use a compiled
  `\b(?:kw1|kw2|...)\b` regex (`_has_fashion_keyword` / `_FASHION_KEYWORD_RE`) for this
  reason — replicate that pattern rather than a bare substring check if you add keywords.
- Ripley: a numeric category-code prefix (`R12`, observed empirically, not from a public
  taxonomy) with the same word-boundary keyword fallback for unmapped codes.
- Oechsle: category path starts with `/moda/` (VTEX exposes real category paths, no
  keyword heuristic needed).

**Matching (`mvp/matcher.py`):** no ML model — `similarity()` blends Jaccard token overlap
(60%) with `difflib.SequenceMatcher` ratio (40%) over normalized/accent-stripped titles,
then boosts matching brands (+0.15) or heavily penalizes mismatched brands (×0.5).
`find_alternatives()` filters by a minimum similarity threshold, collapses near-duplicate
listings within the same retailer (e.g. color variants of one SKU) down to their cheapest
instance, and returns the top N sorted by similarity then price.

### API (`api/`)

`mvp/` is a plain script directory (bare imports like `import scraper_falabella`, not
package-relative), so `api/app/pipeline.py` imports it by adding the `mvp/` folder itself to
`sys.path` and doing `import main as mvp_main` — the same way the CLI resolves it. This was
a deliberate choice over turning `mvp/` into a proper importable package (`mvp/__init__.py`
+ relative imports), which would have broken running `python mvp/main.py` directly. Don't
add `mvp/__init__.py` or change `mvp/`'s scrapers to relative imports without re-checking
this — it's the reason the CLI and the API can both import the same code unmodified.

- `api/app/jobs.py` — `JOBS` is a plain in-memory dict keyed by `job_id`. No database, no
  Redis/Celery. Deliberate for this validation stage: doesn't survive a restart, doesn't
  work with `--workers > 1`. Fine for a single dev/demo server; revisit if this needs to
  run in production with multiple workers.
- `api/app/pipeline.py` — `run_pipeline(job_id, url)` runs as a FastAPI `BackgroundTask`,
  updating `JOBS[job_id]` through stages (`identifying → searching → matching → done`, or
  `not_fashion` / `no_matches` / `error`) so the frontend can poll and show real progress.
  The three retailer `search()` calls run in parallel via `ThreadPoolExecutor` (they use
  blocking `requests`, not async) — one retailer failing doesn't fail the whole job, its
  candidates are just skipped.
- `api/app/routers/comparator.py` — `POST /api/jobs` (validates the domain via
  `scraper_for` *before* creating a job, so unsupported retailers get a `400` immediately)
  and `GET /api/jobs/{job_id}` for polling.
- CORS is locked to `http://localhost:5173` (`api/app/main.py`) — update this if the
  frontend dev port or a deployed origin changes.

### Frontend (`web/`)

Vite + React + **Tailwind v4** (via `@tailwindcss/vite`, not the old `postcss.config.js` +
`tailwind.config.js` setup — v4 needs neither; styling config lives in CSS via
`@import "tailwindcss"` in `web/src/index.css`). No react-router, no axios, no state
library — the whole flow is one `App.jsx` state machine (`idle | analyzing | results`)
polling `GET /api/jobs/{job_id}` every second (`web/src/api/client.js`) until a terminal
status. `not_fashion` / `no_matches` / `error` are rendered as message variants inside
`ResultsScreen.jsx`, not separate routes/screens.

## Known limitations to be aware of when extending

- Ripley's search-results payload has no direct per-product URL, so alternatives sourced
  from Ripley link to a search page rather than the product itself (its own product-page
  URLs, used when Ripley *is* the pasted source link, work fine).
- Ripley's fashion category mapping (`R12`) is empirically observed, not documented —
  expect gaps for categories not yet seen.
- `common.fetch` uses `truststore` to inject the OS trust store into `requests`' SSL
  context; if scrapers start failing with TLS errors, check that first before assuming the
  retailer changed its site.
- `JOBS` in `api/app/jobs.py` is in-memory only (see above) — a known, accepted trade-off,
  not a bug.

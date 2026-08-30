import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import comparator

app = FastAPI(title="Shopper API")

# Comma-separated list, e.g. "http://localhost:5173,https://shopper.pages.dev"
# -- defaults to the Vite dev server so local development keeps working
# without needing this set.
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(comparator.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}

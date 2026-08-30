from typing import Literal

from pydantic import BaseModel, HttpUrl


class Product(BaseModel):
    retailer: str
    title: str | None = None
    brand: str | None = None
    price: float | None = None
    url: str | None = None
    image: str | None = None
    id: str | None = None
    is_fashion: bool = False


class Alternative(Product):
    similarity: float


class JobCreateRequest(BaseModel):
    url: HttpUrl


class JobCreateResponse(BaseModel):
    job_id: str


JobStatus = Literal[
    "pending", "identifying", "searching", "matching",
    "done", "not_fashion", "no_matches", "error",
]


class JobStatusResponse(BaseModel):
    job_id: str
    status: JobStatus
    progress: int
    source: Product | None = None
    alternatives: list[Alternative] | None = None
    best_price: float | None = None
    savings: float | None = None
    error_code: str | None = None
    error_message: str | None = None

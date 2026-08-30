"""In-memory job store for the comparator pipeline.

Deliberately not a database: this validation stage has no accounts or
history, and a plain dict is enough for a single-process dev server. It
does not survive a restart and does not work with --workers > 1 -- both
acceptable trade-offs here (see CLAUDE.md / plan notes).
"""

import uuid

JOBS: dict[str, dict] = {}


def create_job() -> str:
    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"job_id": job_id, "status": "pending", "progress": 0}
    return job_id


def update_job(job_id: str, **fields) -> None:
    JOBS[job_id].update(fields)


def get_job(job_id: str) -> dict | None:
    return JOBS.get(job_id)

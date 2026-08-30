from fastapi import APIRouter, BackgroundTasks, HTTPException

from .. import pipeline
from ..jobs import create_job, get_job
from ..schemas import JobCreateRequest, JobCreateResponse, JobStatusResponse

router = APIRouter(prefix="/api", tags=["comparator"])


@router.post("/jobs", response_model=JobCreateResponse, status_code=202)
def create_comparison_job(payload: JobCreateRequest, background_tasks: BackgroundTasks):
    url = str(payload.url)
    try:
        pipeline.mvp_main.scraper_for(url)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    job_id = create_job()
    background_tasks.add_task(pipeline.run_pipeline, job_id, url)
    return {"job_id": job_id}


@router.get("/jobs/{job_id}", response_model=JobStatusResponse)
def read_job(job_id: str):
    job = get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job no encontrado")
    return job

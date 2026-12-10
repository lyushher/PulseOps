
from fastapi import APIRouter

from app.schemas.metrics import MetricIngest, MetricResponse

router = APIRouter()


@router.post("/ingest", response_model=MetricResponse)
async def ingest_metrics(metric: MetricIngest):
    return MetricResponse(
        message="Metrics received successfully",
        hostname=metric.hostname,
        status="accepted",
    )

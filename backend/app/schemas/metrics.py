
from datetime import datetime, timezone

from pydantic import BaseModel, Field


class MetricIngest(BaseModel):
    hostname: str = Field(..., min_length=1, max_length=255)

    cpu_percent: float = Field(..., ge=0, le=100)
    memory_percent: float = Field(..., ge=0, le=100)
    disk_percent: float = Field(..., ge=0, le=100)

    network_sent_bytes: int = Field(..., ge=0)
    network_received_bytes: int = Field(..., ge=0)

    collected_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class MetricResponse(BaseModel):
    message: str
    hostname: str
    status: str


from fastapi import FastAPI

from app.api.routes.metrics import router as metrics_router

app = FastAPI(
    title="PulseOps API",
    description="Distributed Infrastructure Monitoring Platform",
    version="0.1.0",
)


app.include_router(
    metrics_router,
    prefix="/api/v1/metrics",
    tags=["Metrics"],
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to PulseOps",
        "status": "operational",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "pulseops-api",
    }

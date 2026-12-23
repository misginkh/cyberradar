from fastapi import FastAPI
from backend.app.api.routes import router
from backend.app.api.v1.health import router as health_router

app = FastAPI(
    title="CyberRadar API",
    description="A Cyber Threat Intelligence platform",
    version="0.1.0"
)

app.include_router(router)
app.include_router(health_router, prefix="/api/v1")

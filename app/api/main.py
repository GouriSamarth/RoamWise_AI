
from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from app.core.config import get_settings
from app.core.logging import setup_logging
from app.api.routes.health import router as health_router


settings = get_settings()

setup_logging(settings.LOG_LEVEL)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application startup and shutdown.
    """

    logger.info("Starting RoamWise AI backend")

    yield

    logger.info("Shutting down RoamWise AI backend")


app = FastAPI(
    title=settings.APP_NAME,
    description="Advanced Multi-Agent Travel Intelligence Platform",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(
    health_router,
    prefix=settings.API_V1_PREFIX
)


@app.get("/")
async def root():
    return {
        "application": settings.APP_NAME,
        "message": "RoamWise AI backend is running",
        "docs": "/docs"
    }

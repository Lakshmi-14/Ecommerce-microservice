import logging
import os

from fastapi import FastAPI
from sqlalchemy import text

from app.database import Base, engine
from app.catalog.models import product as _p  # noqa: F401
from app.catalog.controllers.products_router import router as products_router
from app.common import response as envelope

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = FastAPI(title="catalog-service", version="1.0.0")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    logger.info("catalog-service DB ready")


@app.get("/health")
def health():
    with engine.connect() as c:
        c.execute(text("SELECT 1"))
    return envelope.ok({"service": "catalog-service"})


app.include_router(products_router)

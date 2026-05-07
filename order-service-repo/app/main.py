import logging
import os

from fastapi import FastAPI
from sqlalchemy import text

from app.database import Base, engine
from app.orders.models import order as _o  # noqa: F401
from app.orders.controllers.orders_router import router as orders_router
from app.common import response as envelope

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = FastAPI(title="order-service", version="1.0.0")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    logger.info("order-service DB ready; CATALOG_SERVICE_URL=%s", os.getenv("CATALOG_SERVICE_URL", "unset"))


@app.get("/health")
def health():
    with engine.connect() as c:
        c.execute(text("SELECT 1"))
    return envelope.ok({"service": "order-service"})


app.include_router(orders_router)

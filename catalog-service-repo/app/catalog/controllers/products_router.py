from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.common import response as envelope
from app.database import get_db
from app.catalog.services.catalog_service import CatalogService

router = APIRouter(prefix="/api/v1/products", tags=["products"])


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    sku: str = Field(..., min_length=1, max_length=64)
    price: float = Field(..., ge=0)
    stock: int = Field(..., ge=0)


class ProductOut(BaseModel):
    id: int
    name: str
    sku: str
    price: float
    stock: int

    model_config = {"from_attributes": True}


class ReserveBody(BaseModel):
    quantity: int = Field(..., ge=1)


def _to_out(p) -> dict:
    return ProductOut.model_validate(p).model_dump()


@router.get("")
def list_products(db: Session = Depends(get_db)):
    svc = CatalogService(db)
    return envelope.ok([_to_out(p) for p in svc.list_products()])


@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    svc = CatalogService(db)
    p = svc.get_product(product_id)
    if not p:
        return envelope.err("not_found", None)
    return envelope.ok(_to_out(p))


@router.post("")
def create_product(body: ProductCreate, db: Session = Depends(get_db)):
    svc = CatalogService(db)
    try:
        p = svc.create_product(body.name, body.sku, body.price, body.stock)
    except ValueError as e:
        if str(e) == "sku_exists":
            return envelope.err("sku_already_exists", None)
        raise
    return envelope.ok(_to_out(p))


@router.post("/{product_id}/reserve")
def reserve_product(product_id: int, body: ReserveBody, db: Session = Depends(get_db)):
    svc = CatalogService(db)
    try:
        p = svc.reserve_stock(product_id, body.quantity)
    except ValueError as e:
        code = str(e)
        if code == "product_not_found":
            return envelope.err("product_not_found", None)
        if code == "insufficient_stock":
            return envelope.err("insufficient_stock", None)
        return envelope.err(code, None)
    return envelope.ok(_to_out(p))

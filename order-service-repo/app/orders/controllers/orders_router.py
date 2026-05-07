from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.common import response as envelope
from app.database import get_db
from app.orders.services.order_service import OrderService

router = APIRouter(prefix="/api/v1/orders", tags=["orders"])


class OrderCreate(BaseModel):
    product_id: int = Field(..., ge=1)
    quantity: int = Field(..., ge=1)


@router.post("")
def create_order(body: OrderCreate, db: Session = Depends(get_db)):
    svc = OrderService(db)
    try:
        o = svc.create_order(body.product_id, body.quantity)
    except ValueError as e:
        code = str(e)
        if code == "product_not_found":
            return envelope.err("product_not_found", None)
        if code == "insufficient_stock":
            return envelope.err("insufficient_stock", None)
        if code == "catalog_unreachable":
            return envelope.err("catalog_unreachable", None)
        return envelope.err(code, None)
    return envelope.ok({"id": o.id, "product_id": o.product_id, "quantity": o.quantity, "status": o.status})


@router.get("/{order_id}")
def get_order(order_id: int, db: Session = Depends(get_db)):
    svc = OrderService(db)
    o = svc.get_order(order_id)
    if not o:
        return envelope.err("not_found", None)
    return envelope.ok({"id": o.id, "product_id": o.product_id, "quantity": o.quantity, "status": o.status})

@router.get("")
def get_all_orders(db: Session = Depends(get_db)):
    svc = OrderService(db)
    return envelope.ok(svc.get_all_orders())
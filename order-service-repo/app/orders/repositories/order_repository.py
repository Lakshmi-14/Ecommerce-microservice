from typing import Optional, List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.orders.models.order import Order


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, order: Order) -> Order:
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_by_id(self, order_id: int) -> Optional[Order]:
        return self.db.get(Order, order_id)
    
    def get_all_orders(self) -> List[Order]:
        return self.db.scalars(select(Order)).all()
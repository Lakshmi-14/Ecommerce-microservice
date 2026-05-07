from typing import Optional, List

from sqlalchemy.orm import Session

from app.orders.clients.catalog_client import CatalogClient
from app.orders.models.order import Order
from app.orders.repositories.order_repository import OrderRepository


class OrderService:
    def __init__(self, db: Session, catalog: Optional[CatalogClient] = None):
        self.orders = OrderRepository(db)
        self.catalog = catalog or CatalogClient()

    def create_order(self, product_id: int, quantity: int) -> Order:
        try:
            self.catalog.reserve(product_id, quantity)
        except ValueError as e:
            raise
        order = Order(product_id=product_id, quantity=quantity, status="created")
        return self.orders.create(order)

    def get_order(self, order_id: int) -> Optional[Order]:
        return self.orders.get_by_id(order_id)
    
    def get_all_orders(self) -> List[Order]:
        return self.orders.get_all_orders()

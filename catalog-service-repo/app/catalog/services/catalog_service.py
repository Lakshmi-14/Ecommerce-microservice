from typing import List, Optional

from sqlalchemy.orm import Session

from app.catalog.models.product import Product
from app.catalog.repositories.product_repository import ProductRepository


class CatalogService:
    def __init__(self, db: Session):
        self.repo = ProductRepository(db)

    def list_products(self) -> List[Product]:
        return self.repo.list_all()

    def get_product(self, product_id: int) -> Optional[Product]:
        return self.repo.get_by_id(product_id)
    
    def get_all_products(self) -> List[Product]:
        return self.repo.get_all_products()

    def create_product(self, name: str, sku: str, price: float, stock: int) -> Product:
        if self.repo.get_by_sku(sku):
            raise ValueError("sku_exists")
        p = Product(name=name, sku=sku, price=price, stock=stock)
        return self.repo.create(p)

    def reserve_stock(self, product_id: int, quantity: int) -> Product:
        p = self.repo.get_by_id(product_id)
        if not p:
            raise ValueError("product_not_found")
        if p.stock < quantity:
            raise ValueError("insufficient_stock")
        p.stock -= quantity
        return self.repo.save(p)

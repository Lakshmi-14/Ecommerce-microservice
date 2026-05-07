from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.catalog.models.product import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self) -> List[Product]:
        return list(self.db.scalars(select(Product).order_by(Product.id)))

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self.db.get(Product, product_id)
    
    def get_all_products(self) -> List[Product]:
        return self.db.scalars(select(Product)).all()

    def get_by_sku(self, sku: str) -> Optional[Product]:
        return self.db.scalar(select(Product).where(Product.sku == sku))

    def create(self, product: Product) -> Product:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def save(self, product: Product) -> Product:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

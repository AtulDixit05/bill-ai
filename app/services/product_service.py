from typing import List, Optional

from sqlalchemy.orm import Session

from app.repositories.product_repository import ProductRepository
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
)
from app.models.product import Product


class ProductService:

    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def create_product(
        self,
        product_data: ProductCreate,
    ) -> Product:

        return self.repository.create_product(product_data)

    def get_all_products(
        self,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 10,
    ) -> List[Product]:

        return self.repository.get_all_products(
            search=search,
            skip=skip,
            limit=limit,
        )

    def get_product_by_id(
        self,
        product_id: int,
    ) -> Optional[Product]:

        return self.repository.get_product_by_id(product_id)

    def update_product(
        self,
        product_id: int,
        product_data: ProductUpdate,
    ) -> Optional[Product]:

        return self.repository.update_product(
            product_id,
            product_data,
        )

    def delete_product(
        self,
        product_id: int,
    ) -> bool:

        return self.repository.delete_product(product_id)
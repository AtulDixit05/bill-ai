from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


class ProductRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_product(
        self,
        product_data: ProductCreate,
    ) -> Product:

        product = Product(**product_data.model_dump())

        self.db.add(product)
        self.db.flush()
        self.db.refresh(product)

        return product

    def get_all_products(
        self,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 10,
    ) -> List[Product]:

        query = select(Product)

        if search:
            query = query.where(
                Product.product_name.ilike(f"%{search}%")
            )

        query = query.offset(skip).limit(limit)

        result = self.db.execute(query)

        return result.scalars().all()

    def get_product_by_id(
        self,
        product_id: int,
    ) -> Optional[Product]:

        query = select(Product).where(
            Product.id == product_id
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def update_product(
        self,
        product_id: int,
        product_data: ProductUpdate,
    ) -> Optional[Product]:

        product = self.get_product_by_id(product_id)

        if not product:
            return None

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(product, key, value)

        self.db.commit()
        self.db.refresh(product)

        return product

    def delete_product(
        self,
        product_id: int,
    ) -> bool:

        product = self.get_product_by_id(product_id)

        if not product:
            return False

        self.db.delete(product)
        self.db.commit()

        return True

    def get_product_by_name(
            self,
            product_name: str,
            ) -> Product | None:

        query = select(Product).where(
            Product.product_name == product_name
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()
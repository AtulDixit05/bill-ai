from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):

    product_name: str
    hsn_code: str | None = None
    brand: str | None = None
    group_name: str | None = None
    unit: str | None = None
    purchase_price: Decimal | None = None
    selling_price: Decimal
    is_active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):

    product_name: str | None = None
    hsn_code: str | None = None
    brand: str | None = None
    group_name: str | None = None
    unit: str | None = None
    purchase_price: Decimal | None = None
    selling_price: Decimal | None = None
    is_active: bool | None = None


class ProductResponse(ProductBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True,
    )
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class BillItemBase(BaseModel):

    bill_id: int

    product_id: int

    quantity: Decimal

    unit_price: Decimal

    discount_percentage: Decimal

    discount_amount: Decimal

    total_price: Decimal


class BillItemCreate(BillItemBase):
    pass


class BillItemUpdate(BaseModel):

    quantity: Decimal | None = None

    unit_price: Decimal | None = None

    discount_percentage: Decimal | None = None

    discount_amount: Decimal | None = None

    total_price: Decimal | None = None


class BillItemResponse(BillItemBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )

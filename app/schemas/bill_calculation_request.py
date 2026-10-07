from decimal import Decimal

from pydantic import BaseModel, Field


class BillCalculationItem(BaseModel):

    quantity: Decimal = Field (ge=1)

    unit_price: Decimal = Field (ge=0)

    discount_percentage: Decimal = Field ( default=Decimal("0.00"), ge =0, le = 100)


class BillCalculationRequest(BaseModel):

    items: list[BillCalculationItem] = Field(min_length=1)

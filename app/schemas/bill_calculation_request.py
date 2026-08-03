from decimal import Decimal

from pydantic import BaseModel


class BillCalculationItem(BaseModel):

    quantity: Decimal

    unit_price: Decimal

    discount_percentage: Decimal = Decimal("0")


class BillCalculationRequest(BaseModel):

    items: list[BillCalculationItem]
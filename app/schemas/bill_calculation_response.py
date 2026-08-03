from decimal import Decimal

from pydantic import BaseModel


class BillCalculationItemResponse(BaseModel):

    discount_amount: Decimal

    total_price: Decimal


class BillCalculationResponse(BaseModel):

    items: list[BillCalculationItemResponse]

    subtotal: Decimal

    cgst: Decimal

    sgst: Decimal

    igst: Decimal

    total_amount: Decimal
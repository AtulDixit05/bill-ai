from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class BillBase(BaseModel):
    old_bill_number: str | None = None
    bill_date: date

    customer_id: int
    vehicle_id: int

    bill_image_path: str | None = None
    pdf_path: str | None = None

    subtotal: Decimal
    

    cgst: Decimal = Decimal("0.00")
    sgst: Decimal = Decimal("0.00")
    igst: Decimal = Decimal("0.00")

    total_amount: Decimal

    remarks: str | None = None


class BillCreate(BillBase):
    bill_number: str
    hsn_code: str | None = None


class BillUpdate(BaseModel):
    old_bill_number: str | None = None
    bill_date: date | None = None

    customer_id: int | None = None
    vehicle_id: int | None = None

    bill_image_path: str | None = None
    pdf_path: str | None = None

    subtotal: Decimal | None = None
    
    cgst: Decimal | None = None
    sgst: Decimal | None = None
    igst: Decimal | None = None

    total_amount: Decimal | None = None

    hsn_code: str | None = None
    remarks: str | None = None


class BillResponse(BillBase):
    id: int
    bill_number: str
    hsn_code: str | None = None
    model_config = ConfigDict(from_attributes=True)
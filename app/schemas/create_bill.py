from datetime import date
from decimal import Decimal

from pydantic import BaseModel


class CustomerRequest(BaseModel):

    name: str | None = None

    mobile_number: str | None = None

    address: str | None = None

    gst_number: str | None = None

class VehicleRequest(BaseModel):
    vehicle_number: str


class BillRequest(BaseModel):
    old_bill_number: str | None = None
    bill_date: date

    bill_image_path: str | None = None
    pdf_path: str | None = None

    subtotal: Decimal
    

    cgst: Decimal = Decimal("0.00")
    sgst: Decimal = Decimal("0.00")
    igst: Decimal = Decimal("0.00")

    total_amount: Decimal
    hsn_code: str | None = None
    remarks: str | None = None


class BillItemRequest(BaseModel):

    product_id: int

    quantity: Decimal

    unit_price: Decimal

    discount_percentage: Decimal = Decimal("0.00")

    total_price: Decimal


class CreateBillRequest(BaseModel):
    customer: CustomerRequest
    vehicle: VehicleRequest
    bill: BillRequest
    items: list[BillItemRequest]
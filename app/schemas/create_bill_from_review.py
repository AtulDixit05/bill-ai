from datetime import date
from decimal import Decimal

from pydantic import BaseModel


class ReviewedCustomer(BaseModel):

    name: str | None = None

    mobile_number: str | None = None

    address: str | None = None

    gst_number: str | None = None


class ReviewedVehicle(BaseModel):

    vehicle_number: str


class ReviewedBill(BaseModel):

    old_bill_number: str | None = None

    bill_date: date

    hsn_code: str | None = None

    subtotal: Decimal

    cgst: Decimal = Decimal("0.00")
    sgst: Decimal = Decimal("0.00")
    igst: Decimal = Decimal("0.00")

    total_amount: Decimal

    remarks: str | None = None

    bill_image_path: str | None = None
    pdf_path: str | None = None


class ReviewedBillItem(BaseModel):

    product_id: int

    quantity: Decimal

    unit_price: Decimal

    discount_percentage: Decimal = Decimal("0.00")

    total_price: Decimal

    ocr_text: str | None = None


class CreateBillFromReviewRequest(BaseModel):

    customer: ReviewedCustomer

    vehicle: ReviewedVehicle

    bill: ReviewedBill

    items: list[ReviewedBillItem]
from sqlalchemy.orm import Session

from app.models.bill import Bill

from app.repositories.ocr_memory_repository import (
    OCRMemoryRepository,
)

from app.schemas.create_bill import (
    BillItemRequest,
    BillRequest,
    CreateBillRequest,
    CustomerRequest,
    VehicleRequest,
)

from app.schemas.create_bill_from_review import (
    CreateBillFromReviewRequest,
)

from app.schemas.ocr_memory import (
    OCRMemoryCreate,
)

from app.services.bill_creation_service import (
    BillCreationService,
)


class BillReviewService:

    def __init__(
        self,
        db: Session,
    ):
        self.db = db

        self.bill_creation_service = BillCreationService(
            db
        )

        self.ocr_memory_repository = OCRMemoryRepository(
            db
        )

    def create_bill(
        self,
        request: CreateBillFromReviewRequest,
    ) -> Bill:

        generated_pdf_path = None

        try:

            bill_items = []

            for item in request.items:

                bill_items.append(
                    BillItemRequest(
                        product_id=item.product_id,
                        quantity=item.quantity,
                        unit_price=item.unit_price,
                        discount_percentage=item.discount_percentage,
                        total_price=item.total_price,
                    )
                )

            create_bill_request = CreateBillRequest(
                customer=CustomerRequest(
                    name=request.customer.name,
                    mobile_number=request.customer.mobile_number,
                    address=request.customer.address,
                    gst_number=request.customer.gst_number,
                ),
                vehicle=VehicleRequest(
                    vehicle_number=request.vehicle.vehicle_number,
                ),
                bill=BillRequest(
                    old_bill_number=request.bill.old_bill_number,
                    bill_date=request.bill.bill_date,
                    bill_image_path=request.bill.bill_image_path,
                    pdf_path=request.bill.pdf_path,
                    hsn_code=request.bill.hsn_code,
                    subtotal=request.bill.subtotal,
                    cgst=request.bill.cgst,
                    sgst=request.bill.sgst,
                    igst=request.bill.igst,
                    total_amount=request.bill.total_amount,
                    remarks=request.bill.remarks,
                ),
                items=bill_items,
            )

            bill = self.bill_creation_service.create_bill_records(
                create_bill_request
            )

            for item in request.items:

                if not item.ocr_text:
                    continue

                existing = (
                    self.ocr_memory_repository.get_by_ocr_text(
                        item.ocr_text
                    )
                )

                if existing:
                    continue

                self.ocr_memory_repository.create(
                    OCRMemoryCreate(
                        ocr_text=item.ocr_text,
                        product_id=item.product_id,
                        source="USER",
                        confidence=100,
                    )
                )

            generated_pdf_path = (
                self.bill_creation_service.generate_pdf_for_bill(
                    bill
                )
            )

            self.db.commit()

            self.db.refresh(
                bill
            )

            return bill

        except Exception:

            self.db.rollback()
            self.bill_creation_service.remove_generated_pdf(
                generated_pdf_path
            )

            raise

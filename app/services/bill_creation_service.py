from pathlib import Path

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.customer_repository import CustomerRepository
from app.repositories.vehicle_repository import VehicleRepository
from app.repositories.bill_repository import BillRepository
from app.repositories.bill_item_repository import BillItemRepository
from app.repositories.product_repository import ProductRepository

from app.schemas.create_bill import (
    CreateBillRequest,
    CustomerRequest,
    VehicleRequest,
)

from app.schemas.bill import BillCreate
from app.schemas.customer import CustomerCreate
from app.schemas.vehicle import VehicleCreate

from app.schemas.bill_calculation_request import (
    BillCalculationItem,
    BillCalculationRequest,
)

from app.services.bill_calculation_service import (
    BillCalculationService,
)
from app.services.pdf_service import PDFService

from app.models.bill import Bill
from app.models.bill_item import BillItem
from app.models.customer import Customer
from app.models.vehicle import Vehicle


class BillCreationService:

    def __init__(self, db: Session):
        self.db = db

        self.customer_repository = CustomerRepository(db)
        self.vehicle_repository = VehicleRepository(db)
        self.bill_repository = BillRepository(db)
        self.bill_item_repository = BillItemRepository(db)
        self.product_repository = ProductRepository(db)
        self.pdf_service = PDFService(db)
        self.bill_calculation_service = BillCalculationService()

    def _generate_bill_number(self) -> str:

        last_bill = self.bill_repository.get_last_bill()

        if last_bill is None:
            return "INV-000001"

        try:
            last_number = int(
                last_bill.bill_number.split("-")[1]
            )

        except (IndexError, ValueError):

            raise ValueError(
                f"Invalid bill number format: {last_bill.bill_number}"
            )

        return f"INV-{last_number + 1:06d}"

    def _find_or_create_customer(
        self,
        customer_data: CustomerRequest,
    ) -> Customer:

        if customer_data.mobile_number:

            customer = (
                self.customer_repository
                .get_customer_by_mobile_number(
                    customer_data.mobile_number
                )
            )

            if customer:
                return customer

        if customer_data.name:

            customer = (
                self.customer_repository
                .get_customer_by_name(
                    customer_data.name
                )
            )

            if customer:
                return customer

        if (
            not customer_data.name
            and not customer_data.mobile_number
        ):

            customer = (
                self.customer_repository
                .get_walk_in_customer()
            )

            if customer:
                return customer

            return self.customer_repository.create_customer(
                CustomerCreate(
                    name="Walk-in Customer",
                    mobile_number=None,
                    address=None,
                    gst_number=None,
                )
            )

        return self.customer_repository.create_customer(
            CustomerCreate(
                **customer_data.model_dump()
            )
        )

    def _find_or_create_vehicle(
        self,
        vehicle_data: VehicleRequest,
        customer_id: int,
    ) -> Vehicle:

        vehicle = (
            self.vehicle_repository
            .get_vehicle_by_number(
                vehicle_data.vehicle_number
            )
        )

        if vehicle:
            return vehicle

        return self.vehicle_repository.create_vehicle(
            VehicleCreate(
                **vehicle_data.model_dump(),
                customer_id=customer_id,
            )
        )

    def create_bill_records(
        self,
        request: CreateBillRequest,
    ) -> Bill:

        for item in request.items:
            product = self.product_repository.get_product_by_id(
                item.product_id
            )

            if product is None:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Product with id {item.product_id} not found.",
                )

        bill_number = self._generate_bill_number()

        customer = self._find_or_create_customer(
            request.customer
        )

        vehicle = self._find_or_create_vehicle(
            request.vehicle,
            customer.id,
        )

        calculation_request = BillCalculationRequest(
            items=[
                BillCalculationItem(
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    discount_percentage=item.discount_percentage,
                )
                for item in request.items
            ]
        )

        calculation_result = (
            self.bill_calculation_service.calculate(
                calculation_request
            )
        )

        bill = self.bill_repository.create(
            BillCreate(
                bill_number=bill_number,
                old_bill_number=request.bill.old_bill_number,
                bill_date=request.bill.bill_date,
                customer_id=customer.id,
                vehicle_id=vehicle.id,
                bill_image_path=request.bill.bill_image_path,
                pdf_path=request.bill.pdf_path,
                subtotal=calculation_result.subtotal,
                cgst=calculation_result.cgst,
                sgst=calculation_result.sgst,
                igst=calculation_result.igst,
                total_amount=calculation_result.total_amount,
                hsn_code=request.bill.hsn_code,
                remarks=request.bill.remarks,
            )
        )

        bill_items = []

        for index, item in enumerate(request.items):

            bill_items.append(
                BillItem(
                    bill_id=bill.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    discount_percentage=item.discount_percentage,
                    discount_amount=calculation_result.items[index].discount_amount,
                    total_price=calculation_result.items[index].total_price,
                )
            )

        self.bill_item_repository.create_many(
            bill_items
        )

        return bill

    def generate_pdf_for_bill(
        self,
        bill: Bill,
    ) -> str:

        pdf_path = self.pdf_service.generate_pdf(bill.id)
        bill.pdf_path = pdf_path
        self.db.flush()

        return pdf_path

    def remove_generated_pdf(
        self,
        pdf_path: str | None,
    ) -> None:

        if pdf_path:
            Path(pdf_path).unlink(missing_ok=True)

    def create_bill(
        self,
        request: CreateBillRequest,
    ) -> Bill:

        generated_pdf_path = None

        try:
            bill = self.create_bill_records(request)
            generated_pdf_path = self.generate_pdf_for_bill(bill)

            self.db.commit()
            self.db.refresh(bill)

            return bill
        except Exception:
            self.db.rollback()
            self.remove_generated_pdf(generated_pdf_path)
            raise


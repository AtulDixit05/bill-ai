from decimal import Decimal

from sqlalchemy.orm import Session

from app.services.ocr_service import OCRService

from app.services.product_matching_service import (
    ProductMatchingService,
)

from app.services.bill_calculation_service import (
    BillCalculationService,
)

from app.schemas.bill_calculation_request import (
    BillCalculationItem,
    BillCalculationRequest,
)


class BillOCRService:

    def __init__(
        self,
        db: Session,
    ):

        self.db = db

        self.ocr_service = OCRService()

        self.product_matching_service = (
            ProductMatchingService(db)
        )

        self.bill_calculation_service = (
            BillCalculationService()
        )

    def process_bill(
        self,
        image_path: str,
    ) -> dict:

        extracted_bill = self.ocr_service.extract_bill(
            image_path
        )

        processed_items = []

        calculation_items = []

        for item in extracted_bill["items"]:

            matching = (
                self.product_matching_service.match_product(
                    extracted_product_name=item["product_name"],
                    quantity=item["quantity"],
                    unit_price=item["unit_price"],
                )
            )

            discount_percentage = Decimal("0")

            processed_item = {
                **item,
                "discount_percentage": discount_percentage,
                "matching": matching,
            }

            processed_items.append(
                processed_item
            )

            calculation_items.append(
                BillCalculationItem(
                    quantity=item["quantity"],
                    unit_price=item["unit_price"],
                    discount_percentage=discount_percentage,
                )
            )

        calculation_result = (
            self.bill_calculation_service.calculate(
                BillCalculationRequest(
                    items=calculation_items,
                )
            )
        )

        for index, item in enumerate(processed_items):

            item["total_price"] = (
                calculation_result.items[index].total_price
            )

        extracted_bill["items"] = processed_items

        extracted_bill["bill"]["subtotal"] = (
            calculation_result.subtotal
        )

        extracted_bill["bill"]["cgst"] = (
            calculation_result.cgst
        )

        extracted_bill["bill"]["sgst"] = (
            calculation_result.sgst
        )

        extracted_bill["bill"]["igst"] = (
            calculation_result.igst
        )

        extracted_bill["bill"]["total_amount"] = (
            calculation_result.total_amount
        )

        return extracted_bill
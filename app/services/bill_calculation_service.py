from decimal import Decimal, ROUND_HALF_UP

from app.core.settings import (
    CGST_PERCENTAGE,
    SGST_PERCENTAGE,
    IGST_PERCENTAGE,
)

from app.schemas.bill_calculation_request import (
    BillCalculationRequest,
)

from app.schemas.bill_calculation_response import (
    BillCalculationItemResponse,
    BillCalculationResponse,
)


class BillCalculationService:

    def calculate(
        self,
        request: BillCalculationRequest,
    ) -> BillCalculationResponse:

        subtotal = Decimal("0.00")

        items = []

        for item in request.items:

            gross_amount = (
                item.quantity
                * item.unit_price
            )

            discount_amount = (
                gross_amount
                * item.discount_percentage
                / Decimal("100")
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP,
            )

            total_price = (
                gross_amount
                - discount_amount
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP,
            )

            subtotal += total_price

            items.append(
                BillCalculationItemResponse(
                    discount_amount=discount_amount,
                    total_price=total_price,
                )
            )

        subtotal = subtotal.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        cgst = (
            subtotal
            * CGST_PERCENTAGE
            / Decimal("100")
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        sgst = (
            subtotal
            * SGST_PERCENTAGE
            / Decimal("100")
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        igst = (
            subtotal
            * IGST_PERCENTAGE
            / Decimal("100")
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        total_amount = (
            subtotal
            + cgst
            + sgst
            + igst
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        return BillCalculationResponse(
            items=items,
            subtotal=subtotal,
            cgst=cgst,
            sgst=sgst,
            igst=igst,
            total_amount=total_amount,
        )
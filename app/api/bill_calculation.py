from fastapi import APIRouter

from app.schemas.bill_calculation_request import (
    BillCalculationRequest,
)

from app.schemas.bill_calculation_response import (
    BillCalculationResponse,
)

from app.services.bill_calculation_service import (
    BillCalculationService,
)

router = APIRouter(
    prefix="/bill",
    tags=["Bill"],
)


@router.post(
    "/calculate",
    response_model=BillCalculationResponse,
)
def calculate_bill(
    request: BillCalculationRequest,
):

    service = BillCalculationService()

    return service.calculate(request)
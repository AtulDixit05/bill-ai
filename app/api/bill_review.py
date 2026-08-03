from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.bill import BillResponse
from app.schemas.create_bill_from_review import (
    CreateBillFromReviewRequest,
)

from app.services.bill_review_service import (
    BillReviewService,
)

router = APIRouter(
    prefix="/bill",
    tags=["Bill Review"],
)


@router.post(
    "/create-from-review",
    response_model=BillResponse,
)
def create_bill_from_review(
    request: CreateBillFromReviewRequest,
    db: Session = Depends(get_db),
):

    service = BillReviewService(db)

    return service.create_bill(request)
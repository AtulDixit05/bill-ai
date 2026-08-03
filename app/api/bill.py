from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse

from app.core.database import get_db

from app.schemas.bill import (
    BillCreate,
    BillResponse,
    BillUpdate,
)

from app.schemas.create_bill import CreateBillRequest

from app.services.bill_service import BillService
from app.services.bill_creation_service import BillCreationService

router = APIRouter(
    prefix="/bills",
    tags=["Bills"],
)


@router.post(
    "/create",
    response_model=BillResponse,
)
def create_bill(
    request: CreateBillRequest,
    db: Session = Depends(get_db),
):
    service = BillCreationService(db)
    return service.create_bill(request)


@router.post(
    "/",
    response_model=BillResponse,
)
def create_bill_direct(
    bill: BillCreate,
    db: Session = Depends(get_db),
):
    service = BillService(db)
    return service.create_bill(bill)


@router.get(
    "/",
    response_model=List[BillResponse],
)
def get_all_bills(
    db: Session = Depends(get_db),
):
    service = BillService(db)
    return service.get_all_bills()

@router.get(
    "/{bill_id}/pdf",
)
def download_bill_pdf(
    bill_id: int,
    db: Session = Depends(get_db),
):

    service = BillService(db)

    pdf_path = service.get_bill_pdf_path(
        bill_id
    )

    if not pdf_path:

        raise HTTPException(
            status_code=404,
            detail="PDF not found",
        )

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename=pdf_path.name,
    )

@router.get(
    "/{bill_id}",
    response_model=BillResponse,
)
def get_bill(
    bill_id: int,
    db: Session = Depends(get_db),
):
    service = BillService(db)

    bill = service.get_bill_by_id(bill_id)

    if not bill:
        raise HTTPException(
            status_code=404,
            detail="Bill not found",
        )

    return bill


@router.patch(
    "/{bill_id}",
    response_model=BillResponse,
)
def update_bill(
    bill_id: int,
    bill: BillUpdate,
    db: Session = Depends(get_db),
):
    service = BillService(db)

    updated_bill = service.update_bill(
        bill_id,
        bill,
    )

    if not updated_bill:
        raise HTTPException(
            status_code=404,
            detail="Bill not found",
        )

    return updated_bill


@router.delete(
    "/{bill_id}",
)
def delete_bill(
    bill_id: int,
    db: Session = Depends(get_db),
):
    service = BillService(db)

    deleted = service.delete_bill(
        bill_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Bill not found",
        )

    return {
        "message": "Bill deleted successfully"
    }
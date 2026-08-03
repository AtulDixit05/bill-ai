from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.product_matching_service import ProductMatchingService

router = APIRouter(
    prefix="/product-matching",
    tags=["Product Matching"],
)


@router.get("/search")
def search_product(
    product_name: str,
    db: Session = Depends(get_db),
):

    service = ProductMatchingService(db)

    return service.match_product(
        product_name
    )
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.shop_settings import (
    ShopSettingsCreate,
    ShopSettingsResponse,
    ShopSettingsUpdate,
)
from app.services.shop_settings_service import (
    ShopSettingsService,
)

router = APIRouter(
    prefix="/shop-settings",
    tags=["Shop Settings"],
)


@router.post(
    "",
    response_model=ShopSettingsResponse,
)
def create_shop_settings(
    shop_data: ShopSettingsCreate,
    db: Session = Depends(get_db),
):

    service = ShopSettingsService(db)

    return service.create_shop_settings(shop_data)


@router.get(
    "",
    response_model=ShopSettingsResponse,
)
def get_shop_settings(
    db: Session = Depends(get_db),
):

    service = ShopSettingsService(db)

    return service.get_shop_settings()


@router.patch(
    "",
    response_model=ShopSettingsResponse,
)
def update_shop_settings(
    shop_data: ShopSettingsUpdate,
    db: Session = Depends(get_db),
):

    service = ShopSettingsService(db)

    return service.update_shop_settings(shop_data)

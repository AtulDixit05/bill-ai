from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.shop_settings_repository import (
    ShopSettingsRepository,
)
from app.schemas.shop_settings import (
    ShopSettingsCreate,
)


class ShopSettingsService:

    def __init__(self, db: Session):
        self.repository = ShopSettingsRepository(db)

    def create_shop_settings(
        self,
        shop_data: ShopSettingsCreate,
    ):

        existing_shop = self.repository.get_shop_settings()

        if existing_shop:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Shop settings already exist.",
            )

        return self.repository.create(shop_data)

    def get_shop_settings(self):

        shop = self.repository.get_shop_settings()

        if shop is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shop settings not found.",
            )

        return shop

    def update_shop_settings(
        self,
        shop_data: ShopSettingsCreate,
    ):

        shop = self.repository.get_shop_settings()

        if shop is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shop settings not found.",
            )

        return self.repository.update_shop_settings(
            shop,
            shop_data,
        )
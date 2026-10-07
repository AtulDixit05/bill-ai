from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.shop_settings_repository import (
    ShopSettingsRepository,
)
from app.schemas.shop_settings import (
    ShopSettingsCreate,
    ShopSettingsUpdate,
)


class ShopSettingsService:

    def __init__(self, db: Session):
        self.db = db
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

        try:
            shop = self.repository.create(shop_data)
            self.db.commit()
            self.db.refresh(shop)
            return shop
        except Exception:
            self.db.rollback()
            raise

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
        shop_data: ShopSettingsUpdate,
    ):

        shop = self.repository.get_shop_settings()

        if shop is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shop settings not found.",
            )

        try:
            updated_shop = self.repository.update_shop_settings(
                shop,
                shop_data,
            )
            self.db.commit()
            self.db.refresh(updated_shop)
            return updated_shop
        except Exception:
            self.db.rollback()
            raise

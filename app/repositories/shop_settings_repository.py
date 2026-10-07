from sqlalchemy.orm import Session

from app.models.shop_settings import ShopSettings
from app.schemas.shop_settings import (
    ShopSettingsCreate,
    ShopSettingsUpdate,
)


class ShopSettingsRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        shop_data: ShopSettingsCreate,
    ) -> ShopSettings:

        shop = ShopSettings(
            **shop_data.model_dump()
        )

        self.db.add(shop)
        self.db.flush()
        self.db.refresh(shop)

        return shop

    def get_shop_settings(self) -> ShopSettings | None:
        return self.db.query(ShopSettings).first()

    def update_shop_settings(
        self,
        shop: ShopSettings,
        shop_data: ShopSettingsUpdate,
    ) -> ShopSettings:

        update_data = shop_data.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )

        for key, value in update_data.items():
            setattr(shop, key, value)

        self.db.flush()
        self.db.refresh(shop)

        return shop

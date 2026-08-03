from sqlalchemy.orm import Session

from app.models.shop_settings import ShopSettings
from app.schemas.shop_settings import ShopSettingsCreate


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
        self.db.commit()
        self.db.refresh(shop)

        return shop

    def get_shop_settings(self) -> ShopSettings | None:
        return self.db.query(ShopSettings).first()

    def update_shop_settings(
        self,
        shop: ShopSettings,
        shop_data: ShopSettingsCreate,
    ) -> ShopSettings:

        for key, value in shop_data.model_dump().items():
            setattr(shop, key, value)

        self.db.commit()
        self.db.refresh(shop)

        return shop
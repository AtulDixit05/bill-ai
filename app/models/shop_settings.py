from __future__ import annotations

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


class ShopSettings(BaseModel):
    __tablename__ = "shop_settings"

    shop_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    owner_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    address: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )

    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    gst_number: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    bank_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    account_number: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    ifsc_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    upi_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
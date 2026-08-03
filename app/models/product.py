from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, Float, String
from sqlalchemy.orm import Mapped, mapped_column,relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.bill_item import BillItem



class Product(BaseModel):
    __tablename__ = "products"

    product_name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    hsn_code: Mapped[str | None] = mapped_column(String(50), nullable=True)

    brand: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
        index=True,
    )

    group_name: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
        index=True,
    )

    unit: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    purchase_price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.0,
    )

    selling_price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.0,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    bill_items: Mapped[list["BillItem"]] = relationship(
        back_populates="product",
    )
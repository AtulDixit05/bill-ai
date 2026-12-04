from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric , String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.bill import Bill
    from app.models.product import Product


class BillItem(BaseModel):
    __tablename__ = "bill_items"

    bill_id: Mapped[int] = mapped_column(
        ForeignKey("bills.id"),
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
    )

    quantity: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    discount_percentage: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        default=0,
    )

    discount_amount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        default=0,
    )

    total_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    bill: Mapped["Bill"] = relationship(
        back_populates="bill_items",
    )

    hsn_code: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    product: Mapped["Product"] = relationship(
    back_populates="bill_items",
    )
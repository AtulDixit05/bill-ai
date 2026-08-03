from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.vehicle import Vehicle
    from app.models.bill import Bill


class Customer(BaseModel):
    __tablename__ = "customers"

    name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    mobile_number: Mapped[str | None] = mapped_column(
        String(15),
        unique=True,
        index=True,
        nullable=True,
    )

    address: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    gst_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    vehicles: Mapped[list["Vehicle"]] = relationship(
        "Vehicle",
        back_populates="customer",
        cascade="all, delete-orphan",
    )

    bills: Mapped[list["Bill"]] = relationship(
        back_populates="customer",
    )
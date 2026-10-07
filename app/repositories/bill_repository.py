from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.bill import Bill
from app.models.bill_item import BillItem
from app.schemas.bill import BillCreate, BillUpdate


class BillRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        bill: BillCreate,
    ) -> Bill:

        db_bill = Bill(**bill.model_dump())

        self.db.add(db_bill)
        self.db.flush()
        self.db.refresh(db_bill)

        return db_bill

    def get_by_id(
        self,
        bill_id: int,
    ) -> Bill | None:

        query = (
            select(Bill)
            .where(Bill.id == bill_id)
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_bill_details(
        self,
        bill_id: int,
    ) -> Bill | None:

        query = (
            select(Bill)
            .options(
                joinedload(Bill.customer),
                joinedload(Bill.vehicle),
                joinedload(Bill.bill_items).joinedload(BillItem.product),
            )
            .where(Bill.id == bill_id)
        )

        result = self.db.execute(query)

        return result.unique().scalar_one_or_none()

    def get_by_bill_number(
        self,
        bill_number: str,
    ) -> Bill | None:

        query = (
            select(Bill)
            .where(Bill.bill_number == bill_number)
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_all(
        self,
    ) -> list[Bill]:

        query = select(Bill)

        result = self.db.execute(query)

        return result.scalars().all()

    def update(
        self,
        bill_id: int,
        bill: BillUpdate,
    ) -> Bill | None:

        db_bill = self.get_by_id(bill_id)

        if not db_bill:
            return None

        update_data = bill.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_bill,
                key,
                value,
            )

        self.db.flush()

        return db_bill

    def delete(
        self,
        bill_id: int,
    ) -> bool:

        db_bill = self.get_by_id(bill_id)

        if not db_bill:
            return False

        self.db.delete(db_bill)
        self.db.flush()

        return True

    def get_last_bill(
        self,
    ) -> Bill | None:

        query = (
            select(Bill)
            .order_by(Bill.id.desc())
        )

        result = self.db.execute(query)

        return result.scalars().first()

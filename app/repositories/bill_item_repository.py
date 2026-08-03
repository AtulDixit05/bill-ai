from sqlalchemy.orm import Session

from app.models.bill_item import BillItem
from app.schemas.bill_item import BillItemCreate, BillItemUpdate


class BillItemRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        bill_item: BillItemCreate,
    ) -> BillItem:

        db_bill_item = BillItem(**bill_item.model_dump())

        self.db.add(db_bill_item)
        self.db.flush()
        self.db.refresh(db_bill_item)

        return db_bill_item

    def create_many(
        self,
        bill_items: list[BillItem],
    ) -> list[BillItem]:

        self.db.add_all(bill_items)
        self.db.flush()

        for item in bill_items:
            self.db.refresh(item)

        return bill_items

    def get_by_bill(
        self,
        bill_id: int,
    ) -> list[BillItem]:

        return (
            self.db.query(BillItem)
            .filter(BillItem.bill_id == bill_id)
            .all()
        )

    def update(
        self,
        bill_item_id: int,
        bill_item: BillItemUpdate,
    ) -> BillItem | None:

        db_bill_item = (
            self.db.query(BillItem)
            .filter(BillItem.id == bill_item_id)
            .first()
        )

        if not db_bill_item:
            return None

        update_data = bill_item.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_bill_item, key, value)

        self.db.commit()
        self.db.refresh(db_bill_item)

        return db_bill_item

    def delete_by_bill(
        self,
        bill_id: int,
    ) -> bool:

        bill_items = self.get_by_bill(bill_id)

        if not bill_items:
            return False

        for item in bill_items:
            self.db.delete(item)

        self.db.commit()

        return True

    def delete(
        self,
        bill_item_id: int,
    ) -> bool:

        db_bill_item = (
            self.db.query(BillItem)
            .filter(BillItem.id == bill_item_id)
            .first()
        )

        if not db_bill_item:
            return False

        self.db.delete(db_bill_item)
        self.db.commit()

        return True
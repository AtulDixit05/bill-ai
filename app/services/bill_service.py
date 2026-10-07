from typing import List, Optional
from pathlib import Path
from sqlalchemy.orm import Session

from app.models.bill import Bill
from app.repositories.bill_repository import BillRepository
from app.schemas.bill import (
    BillUpdate,
)


class BillService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = BillRepository(db)

    def get_all_bills(self) -> List[Bill]:

        return self.repository.get_all()

    def get_bill_by_id(
        self,
        bill_id: int,
    ) -> Optional[Bill]:

        return self.repository.get_by_id(bill_id)

    def get_bill_by_bill_number(
        self,
        bill_number: str,
    ) -> Optional[Bill]:

        return self.repository.get_by_bill_number(
            bill_number
        )

    def update_bill(
        self,
        bill_id: int,
        bill_data: BillUpdate,
    ) -> Optional[Bill]:

        try:
            bill = self.repository.update(
                bill_id,
                bill_data,
            )

            if bill is None:
                return None

            self.db.commit()
            self.db.refresh(bill)
            return bill
        except Exception:
            self.db.rollback()
            raise

    def delete_bill(
        self,
        bill_id: int,
    ) -> bool:

        try:
            deleted = self.repository.delete(bill_id)

            if deleted:
                self.db.commit()

            return deleted
        except Exception:
            self.db.rollback()
            raise

    def get_bill_pdf_path(
    self,
    bill_id: int,
        ) -> Path | None:

        bill = self.repository.get_by_id(
            bill_id
        )

        if not bill:
            return None

        if not bill.pdf_path:
            return None

        pdf_path = Path(
            bill.pdf_path
        )

        if not pdf_path.exists():
            return None

        return pdf_path

from typing import List, Optional

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_customer(
        self,
        customer_data: CustomerCreate,
    ) -> Customer:

        customer = Customer(**customer_data.model_dump())

        self.db.add(customer)
        self.db.flush()
        self.db.refresh(customer)

        return customer

    def get_all_customers(self) -> List[Customer]:

        query = select(Customer).order_by(Customer.name)

        result = self.db.execute(query)

        return result.scalars().all()

    def get_customer_by_id(
        self,
        customer_id: int,
    ) -> Optional[Customer]:

        query = select(Customer).where(
            Customer.id == customer_id
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_customer_by_mobile_number(
        self,
        mobile_number: str,
    ) -> Optional[Customer]:

        query = select(Customer).where(
            Customer.mobile_number == mobile_number
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_customer_by_name(
        self,
        name: str,
    ) -> Optional[Customer]:

        query = select(Customer).where(
            func.lower(Customer.name) == name.lower()
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_walk_in_customer(
        self,
    ) -> Optional[Customer]:

        query = select(Customer).where(
            Customer.name == "Walk-in Customer"
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def update_customer(
        self,
        customer_id: int,
        customer_data: CustomerUpdate,
    ) -> Optional[Customer]:

        customer = self.get_customer_by_id(customer_id)

        if not customer:
            return None

        update_data = customer_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(customer, key, value)

        self.db.commit()
        self.db.refresh(customer)

        return customer

    def delete_customer(
        self,
        customer_id: int,
    ) -> bool:

        customer = self.get_customer_by_id(customer_id)

        if not customer:
            return False

        self.db.delete(customer)
        self.db.commit()

        return True
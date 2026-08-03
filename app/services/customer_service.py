from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
)


class CustomerService:

    def __init__(self, db: Session):
        self.repository = CustomerRepository(db)

    def create_customer(
        self,
        customer_data: CustomerCreate,
    ) -> Customer:

        return self.repository.create_customer(customer_data)

    def get_all_customers(self) -> List[Customer]:

        return self.repository.get_all_customers()

    def get_customer_by_id(
        self,
        customer_id: int,
    ) -> Optional[Customer]:

        return self.repository.get_customer_by_id(customer_id)

    def get_customer_by_mobile_number(
        self,
        mobile_number: str,
    ) -> Optional[Customer]:

        return self.repository.get_customer_by_mobile_number(
            mobile_number
        )

    def update_customer(
        self,
        customer_id: int,
        customer_data: CustomerUpdate,
    ) -> Optional[Customer]:

        return self.repository.update_customer(
            customer_id,
            customer_data,
        )

    def delete_customer(
        self,
        customer_id: int,
    ) -> bool:

        return self.repository.delete_customer(customer_id)
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.vehicle import Vehicle
from app.repositories.vehicle_repository import VehicleRepository
from app.schemas.vehicle import (
    VehicleCreate,
    VehicleUpdate,
)


class VehicleService:

    def __init__(self, db: Session):
        self.repository = VehicleRepository(db)

    def create_vehicle(
        self,
        vehicle_data: VehicleCreate,
    ) -> Vehicle:

        return self.repository.create_vehicle(vehicle_data)

    def get_all_vehicles(self) -> List[Vehicle]:

        return self.repository.get_all_vehicles()

    def get_vehicle_by_id(
        self,
        vehicle_id: int,
    ) -> Optional[Vehicle]:

        return self.repository.get_vehicle_by_id(vehicle_id)

    def get_vehicle_by_number(
        self,
        vehicle_number: str,
    ) -> Optional[Vehicle]:

        return self.repository.get_vehicle_by_number(
            vehicle_number
        )

    def update_vehicle(
        self,
        vehicle_id: int,
        vehicle_data: VehicleUpdate,
    ) -> Optional[Vehicle]:

        return self.repository.update_vehicle(
            vehicle_id,
            vehicle_data,
        )

    def delete_vehicle(
        self,
        vehicle_id: int,
    ) -> bool:

        return self.repository.delete_vehicle(
            vehicle_id
        )
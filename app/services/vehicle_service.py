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
        self.db = db
        self.repository = VehicleRepository(db)

    def create_vehicle(
        self,
        vehicle_data: VehicleCreate,
    ) -> Vehicle:

        try:
            vehicle = self.repository.create_vehicle(vehicle_data)
            self.db.commit()
            self.db.refresh(vehicle)
            return vehicle
        except Exception:
            self.db.rollback()
            raise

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

        try:
            vehicle = self.repository.update_vehicle(
                vehicle_id,
                vehicle_data,
            )

            if vehicle is None:
                return None

            self.db.commit()
            self.db.refresh(vehicle)
            return vehicle
        except Exception:
            self.db.rollback()
            raise

    def delete_vehicle(
        self,
        vehicle_id: int,
    ) -> bool:

        try:
            deleted = self.repository.delete_vehicle(vehicle_id)

            if deleted:
                self.db.commit()

            return deleted
        except Exception:
            self.db.rollback()
            raise

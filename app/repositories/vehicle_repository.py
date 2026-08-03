from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleUpdate


class VehicleRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_vehicle(
        self,
        vehicle_data: VehicleCreate,
    ) -> Vehicle:

        vehicle = Vehicle(**vehicle_data.model_dump())

        self.db.add(vehicle)
        self.db.flush()
        self.db.refresh(vehicle)

        return vehicle

    def get_all_vehicles(self) -> List[Vehicle]:

        query = select(Vehicle).order_by(Vehicle.vehicle_number)

        result = self.db.execute(query)

        return result.scalars().all()

    def get_vehicle_by_id(
        self,
        vehicle_id: int,
    ) -> Optional[Vehicle]:

        query = select(Vehicle).where(
            Vehicle.id == vehicle_id
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def get_vehicle_by_number(
        self,
        vehicle_number: str,
    ) -> Optional[Vehicle]:

        query = select(Vehicle).where(
            Vehicle.vehicle_number == vehicle_number
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def update_vehicle(
        self,
        vehicle_id: int,
        vehicle_data: VehicleUpdate,
    ) -> Optional[Vehicle]:

        vehicle = self.get_vehicle_by_id(vehicle_id)

        if not vehicle:
            return None

        update_data = vehicle_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(vehicle, key, value)

        self.db.commit()
        self.db.refresh(vehicle)

        return vehicle

    def delete_vehicle(
        self,
        vehicle_id: int,
    ) -> bool:

        vehicle = self.get_vehicle_by_id(vehicle_id)

        if not vehicle:
            return False

        self.db.delete(vehicle)
        self.db.commit()

        return True
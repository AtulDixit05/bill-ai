from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.vehicle import (
    VehicleCreate,
    VehicleResponse,
    VehicleUpdate,
)
from app.services.vehicle_service import VehicleService

router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"],
)


@router.post(
    "/",
    response_model=VehicleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_vehicle(
    vehicle: VehicleCreate,
    db: Session = Depends(get_db),
):

    service = VehicleService(db)

    return service.create_vehicle(vehicle)


@router.get(
    "/",
    response_model=List[VehicleResponse],
)
def get_all_vehicles(
    db: Session = Depends(get_db),
):

    service = VehicleService(db)

    return service.get_all_vehicles()


@router.get(
    "/{vehicle_id}",
    response_model=VehicleResponse,
)
def get_vehicle_by_id(
    vehicle_id: int,
    db: Session = Depends(get_db),
):

    service = VehicleService(db)

    vehicle = service.get_vehicle_by_id(vehicle_id)

    if not vehicle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    return vehicle


@router.patch(
    "/{vehicle_id}",
    response_model=VehicleResponse,
)
def update_vehicle(
    vehicle_id: int,
    vehicle: VehicleUpdate,
    db: Session = Depends(get_db),
):

    service = VehicleService(db)

    updated_vehicle = service.update_vehicle(
        vehicle_id,
        vehicle,
    )

    if not updated_vehicle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    return updated_vehicle


@router.delete(
    "/{vehicle_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
):

    service = VehicleService(db)

    deleted = service.delete_vehicle(
        vehicle_id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    return None
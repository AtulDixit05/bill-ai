from pydantic import BaseModel, ConfigDict


class VehicleBase(BaseModel):
    customer_id: int
    vehicle_number: str


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(BaseModel):
    customer_id: int | None = None
    vehicle_number: str | None = None


class VehicleResponse(VehicleBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
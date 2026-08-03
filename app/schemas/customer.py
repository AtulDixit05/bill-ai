from pydantic import BaseModel, ConfigDict


class CustomerBase(BaseModel):

    name: str | None = None
    mobile_number: str | None = None
    address: str | None = None
    gst_number: str | None = None


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):

    name: str | None = None
    mobile_number: str | None = None
    address: str | None = None
    gst_number: str | None = None


class CustomerResponse(CustomerBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )
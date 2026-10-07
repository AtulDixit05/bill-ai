from pydantic import BaseModel, ConfigDict, EmailStr


class ShopSettingsCreate(BaseModel):
    shop_name: str
    owner_name: str

    address: str

    phone: str
    email: EmailStr

    gst_number: str

    bank_name: str
    account_number: str
    ifsc_code: str
    upi_id: str


class ShopSettingsUpdate(BaseModel):
    shop_name: str | None = None
    owner_name: str | None = None
    address: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    gst_number: str | None = None
    bank_name: str | None = None
    account_number: str | None = None
    ifsc_code: str | None = None
    upi_id: str | None = None


class ShopSettingsResponse(ShopSettingsCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

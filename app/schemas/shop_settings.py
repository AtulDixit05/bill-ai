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


class ShopSettingsResponse(ShopSettingsCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
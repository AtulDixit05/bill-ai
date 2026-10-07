from pydantic import BaseModel, ConfigDict


class OCRMemoryBase(BaseModel):
    ocr_text: str
    product_id: int

    source: str = "USER"
    confidence: int = 100


class OCRMemoryCreate(OCRMemoryBase):
    pass


class OCRMemoryUpdate(BaseModel):
    ocr_text: str | None = None
    product_id: int | None = None

    source: str | None = None
    confidence: int | None = None


class OCRMemoryResponse(OCRMemoryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

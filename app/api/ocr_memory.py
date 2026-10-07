from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.ocr_memory import OCRMemoryCreate
from app.services.ocr_memory_service import OCRMemoryService

router = APIRouter(
    prefix="/ocr-memory",
    tags=["OCR Memory"],
)


@router.post("/")
def save_ocr_memory(
    memory: OCRMemoryCreate,
    db: Session = Depends(get_db),
):
    service = OCRMemoryService(db)
    return service.create_ocr_memory(memory)

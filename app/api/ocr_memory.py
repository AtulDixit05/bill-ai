from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.ocr_memory import OCRMemoryCreate
from app.repositories.ocr_memory_repository import OCRMemoryRepository

router = APIRouter(
    prefix="/ocr-memory",
    tags=["OCR Memory"],
)


@router.post("/")
def save_ocr_memory(
    memory: OCRMemoryCreate,
    db: Session = Depends(get_db),
):

    repository = OCRMemoryRepository(db)

    existing = repository.get_by_ocr_text(
        memory.ocr_text
    )

    if existing:
        return {
            "message": "OCR Memory already exists.",
            "memory": existing,
        }

    new_memory = repository.create(memory)

    db.commit()
    db.refresh(new_memory)

    return {
        "message": "OCR Memory saved successfully.",
        "memory": new_memory,
    }
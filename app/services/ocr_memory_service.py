from sqlalchemy.orm import Session

from app.repositories.ocr_memory_repository import OCRMemoryRepository
from app.schemas.ocr_memory import OCRMemoryCreate


class OCRMemoryService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = OCRMemoryRepository(db)

    def create_ocr_memory(
        self,
        memory_data: OCRMemoryCreate,
    ) -> dict:

        existing = self.repository.get_by_ocr_text(
            memory_data.ocr_text
        )

        if existing:
            return {
                "message": "OCR Memory already exists.",
                "memory": existing,
            }

        try:
            memory = self.repository.create(memory_data)
            self.db.commit()
            self.db.refresh(memory)

            return {
                "message": "OCR Memory saved successfully.",
                "memory": memory,
            }
        except Exception:
            self.db.rollback()
            raise

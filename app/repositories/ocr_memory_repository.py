from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.ocr_memory import OCRMemory
from app.schemas.ocr_memory import (
    OCRMemoryCreate,
    OCRMemoryUpdate,
)


class OCRMemoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        memory_data: OCRMemoryCreate,
    ) -> OCRMemory:

        memory = OCRMemory(
            **memory_data.model_dump()
        )

        self.db.add(memory)
        self.db.flush()
        self.db.refresh(memory)

        return memory

    def get_by_ocr_text(
        self,
        ocr_text: str,
    ) -> OCRMemory | None:

        query = (
            select(OCRMemory)
            .where(
                func.lower(
                    func.trim(OCRMemory.ocr_text)
                )
                == ocr_text.strip().lower()
            )
        )

        result = self.db.execute(query)

        return result.scalar_one_or_none()

    def update(
        self,
        memory_id: int,
        memory_data: OCRMemoryUpdate,
    ) -> OCRMemory | None:

        memory = self.db.get(
            OCRMemory,
            memory_id,
        )

        if not memory:
            return None

        update_data = memory_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                memory,
                key,
                value,
            )

        self.db.flush()
        self.db.refresh(memory)

        return memory

    def delete(
        self,
        memory_id: int,
    ) -> bool:

        memory = self.db.get(
            OCRMemory,
            memory_id,
        )

        if not memory:
            return False

        self.db.delete(memory)
        self.db.flush()

        return True

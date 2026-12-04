from pathlib import Path
import shutil
import uuid

from fastapi import (
    APIRouter,
    Depends,
    File,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.bill_ocr_service import BillOCRService

router = APIRouter(
    prefix="/ocr",
    tags=["OCR"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/extract")
async def extract_bill(
    db: Session = Depends(get_db),
    file: UploadFile = File(...),
):

    extension = Path(file.filename).suffix

    filename = f"{uuid.uuid4()}{extension}"

    image_path = UPLOAD_DIR / filename

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer,
        )

    service = BillOCRService(db)

    result = await service.process_bill(
        str(image_path)
    )

    return result
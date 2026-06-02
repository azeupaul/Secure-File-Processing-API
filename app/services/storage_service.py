from pathlib import Path
import shutil
import uuid
from fastapi import HTTPException
from fastapi import UploadFile
from fastapi import status

from app.core.config import settings


ALLOWED_TYPES = {
    "text/plain",
    "application/pdf",
    "image/png",
    "image/jpeg"
}

MAX_SIZE = 10 * 1024 * 1024


class StorageService:

    def __init__(self):
        self.storage_path = Path(settings.STORAGE_PATH)
        self.storage_path.mkdir(
            parents=True,
            exist_ok=True
        )


    def validate(self, file: UploadFile):
        
        if file.content_type not in ALLOWED_TYPES:
            raise HTTPException(
                status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                detail="Unsupported file type"
            )

        if file.size > MAX_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                detail="File too large"
            )


    def save_file(self, file: UploadFile):

        self.validate(file)

        extension = Path(file.filename).suffix
        generated_name = f"{uuid.uuid4()}{extension}"

        destination = (
            self.storage_path / generated_name
        )

        with destination.open("wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        return {
            "filename": file.filename,
            "stored_name": generated_name,
            "path": str(destination),
            "size": destination.stat().st_size,
            "content_type": file.content_type
        }

from pathlib import Path
import shutil
import uuid
from fastapi import UploadFile

from app.core.config import settings


class StorageService:

    def __init__(self):
        self.storage_path = Path(settings.STORAGE_PATH)
        self.storage_path.mkdir(
            parents=True,
            exist_ok=True
        )

    def save_file(self, file: UploadFile):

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

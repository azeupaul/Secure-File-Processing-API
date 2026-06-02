from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.repositories.file_repository import FileRepository
from app.services.storage_service import StorageService


class FileService:

    def __init__(self):

        self.storage = StorageService()
        self.repository = FileRepository()

    def upload(
        self,
        db: Session,
        file: UploadFile
    ):

        saved = self.storage.save_file(file)

        return self.repository.create(
            db=db,
            filename=saved["filename"],
            path=saved["path"],
            size=saved["size"],
            content_type=saved["content_type"]
        )

    def list_files(
        self,
        db: Session
    ):
        return self.repository.get_all(db)

    def get_file(
        self,
        db: Session,
        file_id: int
    ):
        return self.repository.get_by_id(db, file_id)

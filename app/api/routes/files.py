from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.api.dependencies.db import get_db
from app.schemas.file import FileResponse
from app.services.file_service import FileService

router = APIRouter(
    prefix="/files",
    tags=["Files"]
)

service = FileService()


@router.post(
    "/upload",
    response_model=FileResponse
)
def upload_file(
    file: UploadFile,
    db: Session = Depends(get_db)
):

    return service.upload(
        db,
        file
    )


@router.get(
    "",
    response_model=list[FileResponse]
)
def list_files(
    db: Session = Depends(get_db)
):

    return service.list_files(db)

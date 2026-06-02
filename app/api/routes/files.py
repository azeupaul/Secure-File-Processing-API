from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import UploadFile
from fastapi import status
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
    file = service.list_files(db)

    if not file:
        return []
    return service.list_files(db)


@router.get(
    "/{file_id}",
    response_model=FileResponse
)
def get_file(
    file_id: int,
    db: Session = Depends(get_db)
):
    file = service.get_file(db, file_id)
    if not file:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="File not found"
        )
    
    return file

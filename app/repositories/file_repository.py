from sqlalchemy.orm import Session

from app.models.file import File


class FileRepository:

    def create(
        self,
        db: Session,
        **kwargs
    ):

        file = File(**kwargs)

        db.add(file)
        db.commit()
        db.refresh(file)

        return file

    def get_all(
        self,
        db: Session
    ):

        return db.query(File).all()

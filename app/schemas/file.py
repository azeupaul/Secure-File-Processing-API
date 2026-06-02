from datetime import datetime
from pydantic import BaseModel


class FileResponse(BaseModel):

    id: int
    filename: str
    path: str
    size: int
    content_type: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

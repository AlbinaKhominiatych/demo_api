from datetime import datetime
from app.models.base import CustomBaseModel


class CommentPayload(CustomBaseModel):
    text: str


class CommentResponse(CustomBaseModel):
    id: int
    host_id: int
    text: str
    created_by: int
    created_on: datetime
    edited_on: datetime | None = None

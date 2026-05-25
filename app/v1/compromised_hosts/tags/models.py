from app.models.base import CustomBaseModel


class TagPayload(CustomBaseModel):
    name: str
    color: str | None = None


class TagResponse(CustomBaseModel):
    id: int
    name: str
    color: str | None

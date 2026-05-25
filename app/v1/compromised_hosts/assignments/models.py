from datetime import datetime
from app.models.base import CustomBaseModel


class AssignmentPayload(CustomBaseModel):
    assignee_id: int
    note: str | None = None


class AssignmentResponse(CustomBaseModel):
    id: int
    host_id: int
    assignee_id: int
    note: str | None
    assigned_on: datetime
    assigned_by: int

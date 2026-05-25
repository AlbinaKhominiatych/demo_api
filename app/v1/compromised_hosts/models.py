from datetime import datetime
from pydantic import field_validator
from app.models.base import CustomBaseModel
from enums.compromised_host.credentials_type import CredentialType


class HostBase(CustomBaseModel):
    hostname: str
    ip_address: str | None = None
    cred_type: CredentialType
    metadata_: dict | None = None


class CreateHostPayload(HostBase):
    pass


class UpdateHostPayload(CustomBaseModel):
    hostname: str | None = None
    ip_address: str | None = None
    status: str | None = None


class HostResponse(HostBase):
    id: int
    org_id: int
    status: str
    discovered_on: datetime
    resolved_on: datetime | None = None


class HostListResponse(CustomBaseModel):
    items: list[HostResponse]
    total: int


class HostFilterParams(CustomBaseModel):
    status: str | None = None
    cred_type: CredentialType | None = None
    hostname_contains: str | None = None
    page: int = 1
    page_size: int = 50

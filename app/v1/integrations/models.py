from datetime import datetime
from dataclasses import asdict
from fastapi import HTTPException
from pydantic import field_validator, model_validator

from app.models.base import CustomBaseModel
from app.v1.integrations.details_models import INTEGRATION_MODEL_MAPPING
from enums.integrations.integration_category import IntegrationCategoryType
from enums.integrations.integration_status import IntegrationStatus
from enums.integrations.integration_type import IntegrationType


class IntegrationOption(CustomBaseModel):
    id: int
    name: str
    description: str
    icon: str
    category: IntegrationCategoryType
    docs_url: str | None = None


class ErrorLog(CustomBaseModel):
    id: int
    error: str
    timestamp: datetime


class ConnectedIntegration(IntegrationOption):
    type_id: int
    details: dict
    status: IntegrationStatus
    created_by: str
    created_on: datetime
    updated_on: datetime | None
    paused: bool
    error_logs: list[ErrorLog]

    @field_validator("type_id", mode="before")
    @classmethod
    def validate_type_id(cls, value):
        valid_ids = [e.id for e in IntegrationType]
        if value not in valid_ids:
            raise HTTPException(status_code=400, detail=f"type_id must be one of {valid_ids}")
        return value

    @field_validator("details", mode="before")
    @classmethod
    def remove_none_values(cls, details):
        return {k: v for k, v in details.items() if v is not None}


class GetIntegrationsResponse(CustomBaseModel):
    connected: list[ConnectedIntegration]
    options: list[IntegrationOption]


class IntegrationPayload(CustomBaseModel):
    name: str
    type_id: int
    details: dict

    @field_validator("type_id", mode="before")
    @classmethod
    def validate_type_id(cls, value):
        valid_ids = [e.id for e in IntegrationType]
        if value not in valid_ids:
            raise HTTPException(status_code=400, detail=f"type_id must be one of {valid_ids}")
        return value

    @model_validator(mode="before")
    @classmethod
    def validate_details_by_type_id(cls, values):
        type_id = values.get("type_id")
        details = values.get("details")
        DetailsModel = INTEGRATION_MODEL_MAPPING[type_id]
        parsed = DetailsModel.model_validate(details)
        return {**values, "details": parsed.model_dump()}


class CustomIntegrationException(Exception):
    pass

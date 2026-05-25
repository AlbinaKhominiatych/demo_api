import json
from dataclasses import field
from fastapi import HTTPException
from pydantic import (
    field_validator, EmailStr, ValidationError, Field,
    model_serializer, SerializerFunctionWrapHandler,
)
from typing import Optional, Annotated, Generic, TypeVar

from app.models.base import CustomBaseModel
from enums.alert.alert_type import AlertType
from enums.asset.asset_type import AssetType
from enums.compromised_host.credentials_type import CredentialType
from enums.integrations.integration_event_type import IntegrationEventType
from enums.integrations.integration_type import IntegrationType

T = TypeVar("T")


class SerializedBaseModel(CustomBaseModel):
    @model_serializer(mode="wrap")
    def _serialize_without_nulls(self, handler: SerializerFunctionWrapHandler):
        data = handler(self)
        return {key: value for key, value in data.items() if value is not None}


class NegatableField(CustomBaseModel, Generic[T]):
    """Wraps a list of values with optional negation flag (NOT IN semantics)."""
    values: list[T] = field(default_factory=list)
    is_negated: bool = False


class AlertCondition(SerializedBaseModel):
    type: AlertType
    min_severity: int = None
    asset_tags: NegatableField[str] = None
    asset_types: NegatableField[AssetType] = None


class CompHostCondition(SerializedBaseModel):
    type: CredentialType


class Preference(SerializedBaseModel):
    item_type: IntegrationEventType
    conditions: list[AlertCondition | CompHostCondition] | None = None


class BaseDetails(CustomBaseModel, str_strip_whitespace=True):
    pass


class BaseNotificationDetails(BaseDetails):
    preferences: Annotated[list[Preference], Field(min_length=1)]

    @field_validator("preferences", mode="after")
    @classmethod
    def validate_and_parse_preferences(cls, preferences):
        condition_model_by_item_type = {
            IntegrationEventType.ALERT: AlertCondition,
            IntegrationEventType.COMPROMISED_HOST: CompHostCondition,
        }
        for idx, pref in enumerate(preferences):
            condition_model = condition_model_by_item_type.get(pref.item_type)
            if condition_model is None:
                raise HTTPException(status_code=400, detail=f"Unsupported item_type: {pref.item_type}")
            try:
                if pref.conditions is None:
                    continue
                pref.conditions = [
                    condition_model.model_validate(c.model_dump() if hasattr(c, "model_dump") else c)
                    for c in pref.conditions
                ]
            except ValidationError as e:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid config for preferences[{idx}].conditions: {e.errors()}",
                )
        return preferences


class WebhookDetails(BaseNotificationDetails):
    webhook_url: str
    authorization_header: Optional[str] = None


class SlackDetails(BaseNotificationDetails):
    bot_token: str
    channel_id: str


class EmailDetails(BaseNotificationDetails):
    recipients: list[str]


class JiraDetails(BaseNotificationDetails):
    api_url: str
    api_token: str
    project_key: str
    jira_issue_type_id: str
    username: str
    labels: Optional[list[str]] = None
    assignee_emails: Optional[list[EmailStr]] = None

    @field_validator("assignee_emails", mode="before")
    @classmethod
    def validate_assignee_emails(cls, v):
        if v is None:
            return v
        if not isinstance(v, list):
            raise HTTPException(status_code=400, detail="assignee_emails must be a list")
        cleaned = [e.strip() for e in v if isinstance(e, str) and e.strip()]
        return cleaned or None


class ServiceNowDetails(BaseNotificationDetails):
    target_url: str
    client_id: str
    client_secret: str
    user_name: str
    password: str
    custom_fields: str

    @field_validator("custom_fields", mode="before")
    @classmethod
    def validate_custom_fields(cls, v):
        try:
            json.loads(v.strip())
        except ValueError:
            raise HTTPException(status_code=400, detail="custom_fields must be a valid JSON string.")
        return v


class PagerDutyDetails(BaseNotificationDetails):
    routing_key: str


class SplunkDetails(BaseNotificationDetails):
    event_collector_url: str
    hec_token: str
    validate_ssl: bool


class SyslogDetails(BaseNotificationDetails):
    host: str
    port: int
    protocol: str
    certificate_authority: Optional[str] = None


class AWSDetails(BaseDetails):
    role_arn: str
    external_id: Optional[str] = None
    scan_sub_accounts: Optional[bool] = False


class AzureDetails(BaseDetails):
    client_id: str
    client_secret: str
    tenant_id: str
    subscription_ids: list[str]
    use_all_subscriptions: Optional[bool] = False


class AzureSentinelDetails(BaseNotificationDetails, AzureDetails):
    subscription_id: str
    workspace: str
    resource_group: str


class GCPDetails(BaseDetails):
    service_account_key: str
    project_ids: list[str]
    use_all_projects: bool

    @field_validator("service_account_key", mode="before")
    @classmethod
    def validate_service_account_key(cls, v):
        try:
            json.loads(v.strip())
        except ValueError:
            raise HTTPException(status_code=400, detail="service_account_key must be a valid JSON string.")
        return v


class AWSS3Details(BaseNotificationDetails):
    aws_access_key_id: str
    aws_secret_access_key: str
    aws_region: str
    s3_bucket_name: str
    subdirectory_prefix: str = None


class MondayDetails(BaseNotificationDetails):
    api_token: str
    board_id: str
    group_id: str = None
    column_mapping: str

    @field_validator("column_mapping", mode="before")
    @classmethod
    def validate_column_mapping(cls, v):
        try:
            json.loads(v)
        except ValueError:
            raise HTTPException(status_code=400, detail="column_mapping must be a valid JSON string.")
        return v


class TeamsDetails(BaseNotificationDetails):
    webhook_url: str


class DiscordDetails(BaseNotificationDetails):
    webhook_url: str


INTEGRATION_MODEL_MAPPING = {
    IntegrationType.Webhook.id:       WebhookDetails,
    IntegrationType.Slack.id:         SlackDetails,
    IntegrationType.Email.id:         EmailDetails,
    IntegrationType.Jira.id:          JiraDetails,
    IntegrationType.ServiceNow.id:    ServiceNowDetails,
    IntegrationType.PagerDuty.id:     PagerDutyDetails,
    IntegrationType.Splunk.id:        SplunkDetails,
    IntegrationType.Syslog.id:        SyslogDetails,
    IntegrationType.AWS.id:           AWSDetails,
    IntegrationType.Azure.id:         AzureDetails,
    IntegrationType.AzureSentinel.id: AzureSentinelDetails,
    IntegrationType.GCP.id:           GCPDetails,
    IntegrationType.Teams.id:         TeamsDetails,
    IntegrationType.Discord.id:       DiscordDetails,
    IntegrationType.AWS_S3.id:        AWSS3Details,
    IntegrationType.Monday.id:        MondayDetails,
}

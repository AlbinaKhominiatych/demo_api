from dataclasses import dataclass
from enum import Enum


@dataclass
class IntegrationTypeValue:
    id: int
    name: str
    description: str
    icon: str
    category: str
    docs_url: str | None = None


class IntegrationType(Enum):
    Webhook       = IntegrationTypeValue(1,  "Webhook",        "Generic webhook notifications",        "webhook",  "notification")
    Slack         = IntegrationTypeValue(2,  "Slack",          "Slack channel notifications",           "slack",    "notification")
    Email         = IntegrationTypeValue(3,  "Email",          "Email notifications",                  "email",    "notification")
    Jira          = IntegrationTypeValue(4,  "Jira",           "Create Jira issues automatically",     "jira",     "ticketing")
    ServiceNow    = IntegrationTypeValue(5,  "ServiceNow",     "ServiceNow incident management",       "servicenow","ticketing")
    PagerDuty     = IntegrationTypeValue(6,  "PagerDuty",      "PagerDuty alerting",                   "pagerduty","notification")
    Splunk        = IntegrationTypeValue(7,  "Splunk",         "Forward events to Splunk SIEM",        "splunk",   "siem")
    AWS           = IntegrationTypeValue(8,  "AWS",            "Amazon Web Services discovery",        "aws",      "cloud")
    Azure         = IntegrationTypeValue(9,  "Azure",          "Microsoft Azure discovery",            "azure",    "cloud")
    GCP           = IntegrationTypeValue(10, "GCP",            "Google Cloud Platform discovery",      "gcp",      "cloud")
    Syslog        = IntegrationTypeValue(11, "Syslog",         "Syslog server output",                 "syslog",   "siem")
    Teams         = IntegrationTypeValue(12, "Teams",          "Microsoft Teams notifications",        "teams",    "notification")
    Discord       = IntegrationTypeValue(13, "Discord",        "Discord channel notifications",        "discord",  "notification")
    AzureSentinel = IntegrationTypeValue(14, "Azure Sentinel", "Forward events to Azure Sentinel",     "sentinel", "siem")
    PagerDutyV2   = IntegrationTypeValue(15, "PagerDuty V2",   "PagerDuty v2 alerting",               "pagerduty","notification")
    AWS_S3        = IntegrationTypeValue(16, "AWS S3",         "Export findings to S3 bucket",        "s3",       "cloud")
    Monday        = IntegrationTypeValue(17, "Monday.com",     "Create Monday.com items",             "monday",   "ticketing")

    @property
    def id(self) -> int:
        return self.value.id

    @classmethod
    def get_by_id(cls, type_id: int) -> "IntegrationType":
        for member in cls:
            if member.value.id == type_id:
                return member
        raise ValueError(f"Unknown integration type id: {type_id}")

from enum import Enum

class IntegrationEventType(str, Enum):
    ALERT            = "alert"
    COMPROMISED_HOST = "compromised_host"

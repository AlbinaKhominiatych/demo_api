from enum import Enum


class IntegrationStatus(str, Enum):
    CONNECTED        = "connected"
    FAILED           = "failed"
    PARTIALLY_FAILED = "partially_failed"
    PENDING          = "pending"

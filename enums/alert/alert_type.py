from enum import Enum
class AlertType(str, Enum):
    VULNERABILITY    = "vulnerability"
    MISCONFIGURATION = "misconfiguration"
    EXPOSURE         = "exposure"

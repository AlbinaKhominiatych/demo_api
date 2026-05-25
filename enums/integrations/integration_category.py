from enum import Enum

class IntegrationCategoryType(str, Enum):
    notification = "notification"
    ticketing    = "ticketing"
    siem         = "siem"
    cloud        = "cloud"

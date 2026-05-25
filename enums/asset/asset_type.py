from enum import Enum
class AssetType(str, Enum):
    DOMAIN      = "domain"
    IP          = "ip"
    CERTIFICATE = "certificate"
    CLOUD       = "cloud"

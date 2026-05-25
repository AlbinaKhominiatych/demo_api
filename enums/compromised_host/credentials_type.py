from enum import Enum
class CredentialType(str, Enum):
    PASSWORD = "password"
    COOKIE   = "cookie"
    TOKEN    = "token"

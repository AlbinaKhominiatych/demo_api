from enum import Enum
class UserPermission(str, Enum):
    INTEGRATIONS_VIEW   = "integrations:view"
    INTEGRATIONS_CREATE = "integrations:create"
    INTEGRATIONS_EDIT   = "integrations:edit"
    HOSTS_VIEW          = "hosts:view"
    HOSTS_EDIT          = "hosts:edit"
    HOSTS_ASSIGN        = "hosts:assign"
    HOSTS_COMMENT       = "hosts:comment"
    HOSTS_TAG           = "hosts:tag"

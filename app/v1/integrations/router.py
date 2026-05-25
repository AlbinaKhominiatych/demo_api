from fastapi import APIRouter, Depends
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.v1.integrations import endpoints as ep
from enums.user.permissions.user_permissions import UserPermission

integrations_router = APIRouter(prefix="/integrations/{org_id}", tags=["Integrations"])

integrations_router.add_api_route(
    "",
    endpoint=ep.get_integrations,
    methods=["GET"],
    dependencies=[Depends(UserPermissionHandler(permissions=[
        UserPermission.INTEGRATIONS_VIEW,
        UserPermission.INTEGRATIONS_EDIT,
    ]))],
)
integrations_router.add_api_route("", endpoint=ep.add_integration,    methods=["POST"])
integrations_router.add_api_route("/{integration_id}", endpoint=ep.update_integration, methods=["PUT"])
integrations_router.add_api_route(
    "/{integration_id}",
    endpoint=ep.delete_integration,
    methods=["DELETE"],
    dependencies=[Depends(UserPermissionHandler(permissions=[UserPermission.INTEGRATIONS_EDIT]))],
)
integrations_router.add_api_route(
    "/{integration_id}/toggle-paused",
    endpoint=ep.toggle_paused_integration,
    methods=["PUT"],
    dependencies=[Depends(UserPermissionHandler(permissions=[UserPermission.INTEGRATIONS_EDIT]))],
)

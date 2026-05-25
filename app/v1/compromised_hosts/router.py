from fastapi import APIRouter, Depends
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.v1.compromised_hosts import endpoints as ep
from app.v1.compromised_hosts.assignments.router import assignments_router
from app.v1.compromised_hosts.comments.router import comments_router
from app.v1.compromised_hosts.tags.router import tags_router
from enums.user.permissions.user_permissions import UserPermission

hosts_router = APIRouter(
    prefix="/compromised-hosts/{org_id}",
    tags=["Compromised Hosts"],
    dependencies=[Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_VIEW]))],
)

hosts_router.add_api_route("",         endpoint=ep.list_hosts,   methods=["GET"])
hosts_router.add_api_route("",         endpoint=ep.create_host,  methods=["POST"])
hosts_router.add_api_route("/{host_id}", endpoint=ep.get_host,   methods=["GET"])
hosts_router.add_api_route("/{host_id}", endpoint=ep.update_host, methods=["PUT"])
hosts_router.add_api_route("/{host_id}/resolve", endpoint=ep.resolve_host, methods=["POST"])

# Sub-resource routers — each host can have assignments, comments and tags
hosts_router.include_router(assignments_router)
hosts_router.include_router(comments_router)
hosts_router.include_router(tags_router)

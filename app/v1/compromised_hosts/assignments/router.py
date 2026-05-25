from fastapi import APIRouter
from app.v1.compromised_hosts.assignments import endpoints as ep

assignments_router = APIRouter(prefix="/{host_id}/assignments", tags=["Host Assignments"])
assignments_router.add_api_route("",                  endpoint=ep.list_assignments,  methods=["GET"])
assignments_router.add_api_route("",                  endpoint=ep.assign_host,       methods=["POST"])
assignments_router.add_api_route("/{assignment_id}",  endpoint=ep.remove_assignment, methods=["DELETE"])

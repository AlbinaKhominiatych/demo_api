from fastapi import APIRouter
from app.v1.compromised_hosts.comments import endpoints as ep

comments_router = APIRouter(prefix="/{host_id}/comments", tags=["Host Comments"])
comments_router.add_api_route("",             endpoint=ep.list_comments, methods=["GET"])
comments_router.add_api_route("",             endpoint=ep.add_comment,   methods=["POST"])
comments_router.add_api_route("/{comment_id}", endpoint=ep.delete_comment, methods=["DELETE"])

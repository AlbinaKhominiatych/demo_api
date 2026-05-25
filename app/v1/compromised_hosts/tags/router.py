from fastapi import APIRouter
from app.v1.compromised_hosts.tags import endpoints as ep

tags_router = APIRouter(prefix="/{host_id}/tags", tags=["Host Tags"])
tags_router.add_api_route("",         endpoint=ep.list_tags,  methods=["GET"])
tags_router.add_api_route("",         endpoint=ep.add_tag,    methods=["POST"])
tags_router.add_api_route("/{tag_id}", endpoint=ep.remove_tag, methods=["DELETE"])

from app.repository.admin_notice_repository import get_latest_notices
from app.service.admin_notice_service import get_notices_service
from app.utils.response import ResponseUtil, ResponseCode
from flask import Blueprint, request
from app.utils.controller import validate_pagination

api_notice_bp = Blueprint("api_notice", __name__, url_prefix="/api/notices")


@api_notice_bp.route("/latest", methods=["GET"])
def _get_latest_notices():
    """公开展示接口：获取最新5条公告"""
    notices = get_latest_notices(limit=5)
    result = [
        {
            "id": n.id,
            "title": n.title,
            "content": n.content,
            "create_time": n.create_time.isoformat() if n.create_time else None
        }
        for n in notices
    ]
    return ResponseUtil.success(data=result)

@api_notice_bp.route("", methods=["GET"])
def get_notices():
    """分页查询公告列表"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)

    result, error = get_notices_service(page, size, keyword)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)
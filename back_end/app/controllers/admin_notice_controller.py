from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_notice_service import (
    get_notices_service,
    admin_create_notice_service,
    admin_update_notice_service,
    admin_delete_notice_service
)

admin_notice_bp = Blueprint("admin_notice", __name__, url_prefix="/admin")


@admin_notice_bp.route("/notices", methods=["GET"])
def get_notices():
    """分页查询公告列表"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)

    result, error = get_notices_service(page, size, keyword)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_notice_bp.route("/notices", methods=["POST"])
@admin_required
def create_notice():
    """管理员发布公告"""
    data = request.get_json()
    if not data or not data.get("title") or not data.get("content"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "标题和内容不能为空")

    result, error = admin_create_notice_service(data["title"], data["content"])
    return ResponseUtil.success(data=result, msg="发布成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_notice_bp.route("/notices/<int:notice_id>", methods=["PUT"])
@admin_required
def update_notice(notice_id):
    """管理员编辑公告"""
    data = request.get_json()
    if not data or not data.get("title") or not data.get("content"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "标题和内容不能为空")

    result, error = admin_update_notice_service(notice_id, data["title"], data["content"])
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_notice_bp.route("/notices/<int:notice_id>", methods=["DELETE"])
@admin_required
def delete_notice(notice_id):
    """管理员删除公告"""
    result, error = admin_delete_notice_service(notice_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

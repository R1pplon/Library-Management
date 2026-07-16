from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_user_service import (
    admin_get_users_service,
    admin_create_user_service,
    admin_update_user_service,
    admin_delete_user_service,
    admin_disable_user_service,
    admin_enable_user_service,
    admin_get_roles_service
)

admin_user_bp = Blueprint("admin_user", __name__, url_prefix="/admin/users")


@admin_user_bp.route("", methods=["GET"])
@admin_required
def get_users():
    """管理员分页查询用户列表"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)

    result, error = admin_get_users_service(page, size, keyword)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_user_bp.route("", methods=["POST"])
@admin_required
def create_user():
    """管理员新增用户"""
    data = request.get_json()
    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    result, error = admin_create_user_service(
        username=data.get("username"),
        password=data.get("password"),
        email=data.get("email"),
        role_id=data.get("role_id")
    )
    return ResponseUtil.success(data=result, msg="创建成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_user_bp.route("/<int:user_id>", methods=["PUT"])
@admin_required
def update_user(user_id):
    """管理员编辑用户信息"""
    data = request.get_json()
    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    if data.get("email") is None and data.get("description") is None and data.get("role_id") is None:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "至少提供一个修改项")

    result, error = admin_update_user_service(
        user_id, data.get("email"), data.get("description"), data.get("role_id")
    )
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_user_bp.route("/<int:user_id>", methods=["DELETE"])
@admin_required
def delete_user(user_id):
    """管理员删除用户"""
    result, error = admin_delete_user_service(user_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_user_bp.route("/<int:user_id>/disable", methods=["POST"])
@admin_required
def disable_user(user_id):
    """管理员禁用用户"""
    result, error = admin_disable_user_service(user_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_user_bp.route("/<int:user_id>/enable", methods=["POST"])
@admin_required
def enable_user(user_id):
    """管理员启用用户"""
    result, error = admin_enable_user_service(user_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_user_bp.route("/roles", methods=["GET"])
@admin_required
def get_roles():
    """获取所有角色列表"""
    result, error = admin_get_roles_service()
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)

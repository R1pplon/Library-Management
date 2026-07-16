# /app/controllers/admin_base_controller.py
from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_base_service import (
    admin_get_publishers_service, admin_create_publisher_service,
    admin_update_publisher_service, admin_delete_publisher_service,
    admin_get_authors_service, admin_create_author_service,
    admin_update_author_service, admin_delete_author_service,
    admin_get_categories_service, admin_create_category_service,
    admin_update_category_service, admin_delete_category_service
)

admin_base_bp = Blueprint("admin_base", __name__)


def _handle_list_request(list_service, list_name):
    """处理列表请求"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)
    result, error = list_service(page, size, keyword)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


def _handle_create_request(data, service_func, required_field, field_name):
    """处理创建请求"""
    value = data.get(required_field)
    if not value:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, f"{field_name}不能为空")
    result, error = service_func(value)
    return ResponseUtil.success(data=result, msg="创建成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


def _handle_update_request(entity_id, data, service_func, required_field, field_name):
    """处理更新请求"""
    value = data.get(required_field)
    if not value:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, f"{field_name}不能为空")
    result, error = service_func(entity_id, value)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


def _handle_delete_request(entity_id, service_func):
    """处理删除请求"""
    result, error = service_func(entity_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


# ==================== 出版社管理 ====================

@admin_base_bp.route("/publishers", methods=["GET"])
def get_publishers():
    return _handle_list_request(admin_get_publishers_service, "出版社")


@admin_base_bp.route("/publishers", methods=["POST"])
@admin_required
def create_publisher():
    data = request.get_json()
    return _handle_create_request(data, admin_create_publisher_service, "name", "出版社名称")


@admin_base_bp.route("/publishers/<int:publisher_id>", methods=["PUT"])
@admin_required
def update_publisher(publisher_id):
    data = request.get_json()
    return _handle_update_request(publisher_id, data, admin_update_publisher_service, "name", "出版社名称")


@admin_base_bp.route("/publishers/<int:publisher_id>", methods=["DELETE"])
@admin_required
def delete_publisher(publisher_id):
    return _handle_delete_request(publisher_id, admin_delete_publisher_service)


# ==================== 作者管理 ====================

@admin_base_bp.route("/authors", methods=["GET"])
def get_authors():
    return _handle_list_request(admin_get_authors_service, "作者")


@admin_base_bp.route("/authors", methods=["POST"])
@admin_required
def create_author():
    data = request.get_json()
    if not data or not data.get("name"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "作者名称不能为空")
    result, error = admin_create_author_service(data["name"], data.get("description"))
    return ResponseUtil.success(data=result, msg="创建成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_base_bp.route("/authors/<int:author_id>", methods=["PUT"])
@admin_required
def update_author(author_id):
    data = request.get_json()
    if not data or not data.get("name"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "作者名称不能为空")
    result, error = admin_update_author_service(author_id, data["name"], data.get("description"))
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_base_bp.route("/authors/<int:author_id>", methods=["DELETE"])
@admin_required
def delete_author(author_id):
    return _handle_delete_request(author_id, admin_delete_author_service)


# ==================== 分类管理 ====================

@admin_base_bp.route("/categories", methods=["GET"])
def get_categories():
    return _handle_list_request(admin_get_categories_service, "分类")


@admin_base_bp.route("/categories", methods=["POST"])
@admin_required
def create_category():
    data = request.get_json()
    if not data or not data.get("name"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "分类名称不能为空")
    result, error = admin_create_category_service(data["name"], data.get("description"))
    return ResponseUtil.success(data=result, msg="创建成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_base_bp.route("/categories/<int:category_id>", methods=["PUT"])
@admin_required
def update_category(category_id):
    data = request.get_json()
    if not data or not data.get("name"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "分类名称不能为空")
    result, error = admin_update_category_service(category_id, data["name"], data.get("description"))
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_base_bp.route("/categories/<int:category_id>", methods=["DELETE"])
@admin_required
def delete_category(category_id):
    return _handle_delete_request(category_id, admin_delete_category_service)

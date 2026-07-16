from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_book_service import (
    admin_get_books_service,
    admin_create_book_service,
    admin_update_book_service,
    admin_delete_book_service,
    admin_get_book_options_service
)

admin_book_bp = Blueprint("admin_book", __name__, url_prefix="/admin/books")


@admin_book_bp.route("", methods=["GET"])
@admin_required
def get_books():
    """管理员分页查询图书列表"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)
    status = request.args.get("status", type=int)

    result, error = admin_get_books_service(page, size, keyword, status)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_book_bp.route("/options", methods=["GET"])
@admin_required
def get_book_options():
    """获取图书管理所需的下拉选项数据"""
    result, error = admin_get_book_options_service()
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_book_bp.route("", methods=["POST"])
@admin_required
def create_book():
    """管理员新增图书"""
    data = request.get_json()
    if not data or not data.get("title"):
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "图书标题不能为空")

    result, error = admin_create_book_service(
        title=data["title"],
        isbn=data.get("isbn"),
        publisher_id=data.get("publisher_id"),
        category_id=data.get("category_id"),
        author_ids=data.get("author_ids"),
        price=data.get("price"),
        cover_url=data.get("cover_url"),
        score=data.get("score")
    )
    return ResponseUtil.success(data=result, msg="创建成功", code=201) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_book_bp.route("/<int:book_id>", methods=["PUT"])
@admin_required
def update_book(book_id):
    """管理员编辑图书"""
    data = request.get_json()
    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    result, error = admin_update_book_service(
        book_id=book_id,
        title=data.get("title"),
        isbn=data.get("isbn"),
        publisher_id=data.get("publisher_id"),
        category_id=data.get("category_id"),
        author_ids=data.get("author_ids"),
        price=data.get("price"),
        cover_url=data.get("cover_url"),
        score=data.get("score"),
        status=data.get("status")
    )
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_book_bp.route("/<int:book_id>", methods=["DELETE"])
@admin_required
def delete_book(book_id):
    """管理员删除图书"""
    result, error = admin_delete_book_service(book_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

from app.repository.admin_book_repository import get_books_paginated, get_book_detail_by_id
from app.repository.admin_notice_repository import get_latest_notices
from app.service.api_book_service import api_get_books_service, api_get_book_detail_service
from app.utils.controller import validate_pagination
from app.utils.response import ResponseUtil, ResponseCode
from flask import Blueprint, request

api_book_bp = Blueprint("api_book", __name__, url_prefix="/api/books")


@api_book_bp.route("", methods=["GET"])
def get_books():
    """公开接口：分页查询图书列表"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    keyword = request.args.get("keyword", type=str)
    category_id = request.args.get("category_id", type=int)

    result, error = api_get_books_service(page, size, keyword, category_id)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@api_book_bp.route("/<int:book_id>", methods=["GET"])
def get_book_detail(book_id):
    """公开展示接口：获取图书详情"""
    result, error = api_get_book_detail_service(book_id)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.NOT_FOUND, error)

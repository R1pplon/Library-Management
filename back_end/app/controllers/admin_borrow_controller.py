from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_borrow_service import (
    admin_get_borrows_service,
    admin_confirm_return_service,
    admin_mark_loss_service
)

admin_borrow_bp = Blueprint("admin_borrow", __name__, url_prefix="/admin/borrows")


@admin_borrow_bp.route("", methods=["GET"])
@admin_required
def get_borrows():
    """管理员分页查询所有借阅记录"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    status = request.args.get("status", type=int)
    username = request.args.get("username", type=str)

    result, error = admin_get_borrows_service(page, size, status, username)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_borrow_bp.route("/<int:record_id>/return", methods=["POST"])
@admin_required
def confirm_return(record_id):
    """管理员确认归还"""
    result, error = admin_confirm_return_service(record_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)


@admin_borrow_bp.route("/<int:record_id>/loss", methods=["POST"])
@admin_required
def mark_loss(record_id):
    """管理员标记挂失"""
    result, error = admin_mark_loss_service(record_id)
    return ResponseUtil.success(data=None, msg=result) if not error else ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

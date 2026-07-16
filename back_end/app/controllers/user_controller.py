from flask import Blueprint, request
from app.service.user_service import (
    get_user_profile_service, update_user_profile_service,
    get_borrow_records_service, create_borrow_service, apply_return_service,
    get_collects_service, add_collect_service, delete_collect_service
)
from app.decorators.auth import auth_required
from app.utils.response import ResponseUtil, ResponseCode

user_bp = Blueprint("user", __name__)


@user_bp.route("/profile", methods=["GET"])
@auth_required
def get_profile():
    """
    获取当前用户详细信息
    """
    result, error = get_user_profile_service()
    if error:
        return ResponseUtil.error(ResponseCode.NOT_FOUND, error)

    return ResponseUtil.success(data=result)


@user_bp.route("/profile", methods=["PUT"])
@auth_required
def update_profile():
    """
    修改个人信息
    请求体:
    {
        "email": "string",
        "description": "string"
    }
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    email = data.get("email")
    description = data.get("description")

    # 至少提供一个可修改字段
    if email is None and description is None:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请提供需要修改的字段")

    result, error = update_user_profile_service(email, description)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=None, msg=result)


@user_bp.route("/borrows", methods=["GET"])
@auth_required
def get_borrows():
    """
    我的借阅记录
    查询参数:
        page: 页码，默认1
        size: 每页条数，默认10
        status: 状态筛选（0-未到期，1-逾期，2-已归还），不传则查询所有
    """
    page = request.args.get("page", 1, type=int)
    size = request.args.get("size", 10, type=int)
    status = request.args.get("status", type=int)

    result, error = get_borrow_records_service(page, size, status)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=result)


@user_bp.route("/borrows", methods=["POST"])
@auth_required
def create_borrow():
    """
    发起借阅申请
    请求体:
    {
        "book_id": int
    }
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    book_id = data.get("book_id")

    if not book_id:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "book_id 不能为空")

    result, error = create_borrow_service(book_id)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=result, msg="借阅成功", code=201)


@user_bp.route("/borrows/<int:record_id>/return", methods=["POST"])
@auth_required
def apply_return(record_id):
    """
    申请归还图书
    """
    result, error = apply_return_service(record_id)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=None, msg=result)


@user_bp.route("/collects", methods=["GET"])
@auth_required
def get_collects():
    """
    我的收藏列表
    查询参数:
        page: 页码，默认1
        size: 每页条数，默认10
        keyword: 搜索关键词，匹配图书标题或作者名称
    """
    page = request.args.get("page", 1, type=int)
    size = request.args.get("size", 10, type=int)
    keyword = request.args.get("keyword", type=str)

    result, error = get_collects_service(page, size, keyword)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=result)


@user_bp.route("/collects", methods=["POST"])
@auth_required
def add_collect():
    """
    添加收藏
    请求体:
    {
        "book_id": int
    }
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    book_id = data.get("book_id")

    if not book_id:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "book_id 不能为空")

    result, error = add_collect_service(book_id)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=result, msg="收藏成功", code=201)


@user_bp.route("/collects/<int:collect_id>", methods=["DELETE"])
@auth_required
def delete_collect(collect_id):
    """
    取消收藏
    """
    result, error = delete_collect_service(collect_id)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=None, msg=result)

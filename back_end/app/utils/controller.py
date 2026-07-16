from functools import wraps
from flask import Blueprint, request, jsonify
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from typing import Callable, Optional, Any


def create_crud_blueprint(
    name: str,
    url_prefix: str,
    list_service: Callable,
    create_service: Callable,
    update_service: Callable,
    delete_service: Callable,
    entity_name: str,
    required_fields: Optional[list] = None
) -> Blueprint:
    """创建CRUD蓝图工厂函数"""

    bp = Blueprint(name, __name__, url_prefix=url_prefix)

    @bp.route("", methods=["GET"])
    @admin_required
    def get_list():
        page = request.args.get("page", 1, type=int)
        size = request.args.get("size", 10, type=int)
        keyword = request.args.get("keyword", None, type=str)

        if page < 1:
            page = 1
        if size < 1 or size > 100:
            size = 10

        result, error = list_service(page, size, keyword)
        if error:
            return ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)
        return ResponseUtil.success(data=result)

    @bp.route("", methods=["POST"])
    @admin_required
    def create():
        data = request.get_json()
        if not data:
            return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

        if required_fields:
            missing = [f for f in required_fields if not data.get(f)]
            if missing:
                return ResponseUtil.error(ResponseCode.BAD_REQUEST, f"缺少必填字段: {', '.join(missing)}")

        kwargs = {k: v for k, v in data.items()}
        result, error = create_service(**kwargs)
        if error:
            return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)
        return ResponseUtil.success(data=result, msg="创建成功", code=201)

    @bp.route("/<int:entity_id>", methods=["PUT"])
    @admin_required
    def update(entity_id):
        data = request.get_json()
        if not data:
            return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

        kwargs = {k: v for k, v in data.items()}
        kwargs['entity_id'] = entity_id
        result, error = update_service(**kwargs)
        if error:
            return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)
        return ResponseUtil.success(data=None, msg=result)

    @bp.route("/<int:entity_id>", methods=["DELETE"])
    @admin_required
    def delete(entity_id):
        result, error = delete_service(entity_id)
        if error:
            return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)
        return ResponseUtil.success(data=None, msg=result)

    return bp


def validate_pagination(page: int, size: int) -> tuple[int, int]:
    """验证分页参数"""
    if page < 1:
        page = 1
    if size < 1 or size > 100:
        size = 10
    return page, size


def handle_service_call(service_func: Callable, *args, **kwargs) -> tuple[Optional[Any], Optional[str]]:
    """统一处理服务调用，简化控制器代码"""
    try:
        return service_func(*args, **kwargs)
    except Exception as e:
        return None, str(e)

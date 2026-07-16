from flask import Blueprint, request
from app.decorators.auth import admin_required
from app.utils.response import ResponseUtil, ResponseCode
from app.utils.controller import validate_pagination
from app.service.admin_dashboard_service import (
    admin_get_dashboard_service,
    admin_get_audit_logs_service,
    admin_get_system_monitor_service
)

admin_dashboard_bp = Blueprint("admin_dashboard", __name__, url_prefix="/admin")


@admin_dashboard_bp.route("/dashboard", methods=["GET"])
@admin_required
def get_dashboard():
    """管理员获取大屏统计数据"""
    result, error = admin_get_dashboard_service()
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)


@admin_dashboard_bp.route("/audit-logs", methods=["GET"])
@admin_required
def get_audit_logs():
    """管理员分页查询审计日志"""
    page, size = validate_pagination(
        request.args.get("page", 1, type=int),
        request.args.get("size", 10, type=int)
    )
    username = request.args.get("username", type=str)

    result, error = admin_get_audit_logs_service(page, size, username)
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)

@admin_dashboard_bp.route("/system/monitor", methods=["GET"])
@admin_required
def get_system_monitor():
    """获取系统监控数据"""
    result, error = admin_get_system_monitor_service()
    return ResponseUtil.success(data=result) if not error else ResponseUtil.error(ResponseCode.INTERNAL_ERROR, error)

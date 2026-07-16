from app.repository.admin_dashboard_repository import (
    get_dashboard_stats,
    get_audit_logs_paginated
)
from app.dto.system_dto import SystemMonitorDTO, CpuInfoDTO, MemoryInfoDTO, DiskInfoDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any

from app.repository.user_repository import get_role_for_user, get_user_by_id


def admin_get_dashboard_service() -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员获取大屏统计数据
    """
    try:
        stats = get_dashboard_stats()
        return stats, None
    except Exception as e:
        return None, f"获取统计数据失败: {str(e)}"


def admin_get_audit_logs_service(page: int, size: int, username: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员分页查询审计日志
    """
    logs, total = get_audit_logs_paginated(page, size, username)

    items = [
        {
            "id": log.id,
            "username": log.username,
            "operation_type": log.operation_type,
            "operation_time": log.operation_time.isoformat() if log.operation_time else None,
            "operator": log.operator,
            "event_info": log.event_info
        }
        for log in logs
    ]

    paged_response = PagedResponseDTO.from_dtos(total, items)
    return paged_response.to_dict(), None

def update_audit_logs_service(
        user_id: int,
        operation_type: str,
        event_info: str
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员新增审计日志
    """
    username = get_user_by_id(user_id).username
    operator = get_role_for_user(user_id).role_name
    from app.repository.admin_dashboard_repository import create_audit_log
    try:
        log = create_audit_log(
            username=username,
            operation_type=operation_type,
            operator=operator,
            event_info=event_info
        )
        return {
            "log_id": log.id,
            "username": log.username,
            "operation_type": log.operation_type,
            "operation_time": log.operation_time.isoformat() if log.operation_time else None,
            "operator": log.operator,
            "event_info": log.event_info
        }, None
    except Exception as e:
        return None, f"创建审计日志失败: {str(e)}"

def admin_get_system_monitor_service() -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    获取系统监控数据
    """
    try:
        import psutil
        # CPU 信息
        cpu_dto = CpuInfoDTO(
            percent=psutil.cpu_percent(interval=1),
            count=psutil.cpu_count()
        )

        # 内存信息
        memory = psutil.virtual_memory()
        memory_dto = MemoryInfoDTO(
            total=memory.total,
            used=memory.used,
            percent=memory.percent
        )

        # 磁盘信息
        disk_dtos = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_dtos.append(DiskInfoDTO(
                    device=partition.device,
                    total=usage.total,
                    used=usage.used,
                    percent=usage.percent
                ))
            except:
                continue

        monitor_dto = SystemMonitorDTO(
            cpu=cpu_dto,
            memory=memory_dto,
            disk=disk_dtos
        )

        return monitor_dto.to_dict(), None
    except ImportError:
        # 如果没有安装 psutil，返回模拟数据
        cpu_dto = CpuInfoDTO(
            percent=0.0,
            count=0,
            message="请安装 psutil 库: pip install psutil"
        )
        memory_dto = MemoryInfoDTO(
            total=0,
            used=0,
            percent=0.0,
            message="请安装 psutil 库: pip install psutil"
        )
        disk_dto = DiskInfoDTO(
            device="N/A",
            total=0,
            used=0,
            percent=0.0,
            message="请安装 psutil 库: pip install psutil"
        )

        monitor_dto = SystemMonitorDTO(
            cpu=cpu_dto,
            memory=memory_dto,
            disk=[disk_dto]
        )

        return monitor_dto.to_dict(), None
    except Exception as e:
        return None, f"获取系统监控数据失败: {str(e)}"

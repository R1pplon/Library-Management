from app.repository.admin_borrow_repository import (
    get_all_borrows_paginated,
    admin_update_borrow_return,
    admin_mark_borrow_loss
)
from app.dto.borrow_admin_dto import BorrowRecordForAdminDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any


def admin_get_borrows_service(page: int, size: int, status: Optional[int] = None, username: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员分页查询借阅记录列表
    """
    records, total = get_all_borrows_paginated(page, size, status, username)

    # 使用 DTO 构建响应数据
    items = [BorrowRecordForAdminDTO.from_model(record) for record in records]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_confirm_return_service(record_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员确认归还
    """
    from app.repository.borrow_record_repository import get_borrow_record_by_id

    # 验证借阅记录是否存在
    record = get_borrow_record_by_id(record_id)
    if not record:
        return None, "借阅记录不存在"

    if record.status == 2:
        return None, "该借阅记录已归还"

    if admin_update_borrow_return(record_id):
        return "确认归还成功", None

    return None, "操作失败"


def admin_mark_loss_service(record_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员标记挂失
    """
    from app.repository.borrow_record_repository import get_borrow_record_by_id

    # 验证借阅记录是否存在
    record = get_borrow_record_by_id(record_id)
    if not record:
        return None, "借阅记录不存在"

    if record.status == 2:
        return None, "该借阅记录已归还"

    if admin_mark_borrow_loss(record_id):
        return "标记挂失成功", None

    return None, "操作失败"

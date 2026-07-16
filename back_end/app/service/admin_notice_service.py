from app.repository.admin_notice_repository import (
    get_notices_paginated,
    get_notice_by_id,
    create_notice,
    update_notice,
    delete_notice
)
from app.dto.notice_dto import NoticeDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any


def get_notices_service(page: int, size: int, keyword: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    分页查询公告列表
    """
    notices, total = get_notices_paginated(page, size, keyword)

    # 使用 DTO 构建响应数据
    items = [NoticeDTO.from_model(n) for n in notices]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_notice_service(title: str, content: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员发布公告
    """
    # 验证必填项
    if not title or not content:
        return None, "标题和内容不能为空"

    try:
        notice = create_notice(title, content)
        # 使用 DTO 返回结果
        return NoticeDTO.create_result(notice), None
    except Exception as e:
        return None, f"发布公告失败: {str(e)}"


def admin_update_notice_service(notice_id: int, title: str, content: str) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员编辑公告
    """
    # 验证是否存在
    notice = get_notice_by_id(notice_id)
    if not notice:
        return None, "公告不存在"

    # 验证必填项
    if not title or not content:
        return None, "标题和内容不能为空"

    if update_notice(notice_id, title, content):
        return "更新成功", None

    return None, "更新失败"


def admin_delete_notice_service(notice_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员删除公告
    """
    # 验证是否存在
    notice = get_notice_by_id(notice_id)
    if not notice:
        return None, "公告不存在"

    if delete_notice(notice_id):
        return "删除成功", None

    return None, "删除失败"

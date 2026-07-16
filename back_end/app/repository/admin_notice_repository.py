from app import db
from app.models.notice import Notice
from typing import List, Optional, Tuple
from datetime import datetime


def get_notices_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None) -> Tuple[List[Notice], int]:
    """
    分页查询公告列表

    Args:
        page: 页码，默认1
        size: 每页条数，默认10
        keyword: 搜索关键词，匹配标题

    Returns:
        (notices, total) 公告列表和总数
    """
    query = Notice.query

    if keyword:
        query = query.filter(Notice.title.like(f'%{keyword}%'))

    pagination = query.order_by(Notice.id.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def get_notice_by_id(notice_id: int) -> Optional[Notice]:
    """根据ID获取公告"""
    return Notice.query.get(notice_id)


def create_notice(title: str, content: str) -> Notice:
    """
    创建公告

    Args:
        title: 公告标题
        content: 公告内容

    Returns:
        Notice: 创建的公告对象
    """
    notice = Notice(
        title=title,
        content=content,
        create_time=datetime.now()
    )
    db.session.add(notice)
    db.session.commit()
    return notice


def update_notice(notice_id: int, title: str, content: str) -> bool:
    """
    更新公告

    Args:
        notice_id: 公告ID
        title: 公告标题
        content: 公告内容

    Returns:
        bool: 是否成功
    """
    notice = Notice.query.get(notice_id)
    if not notice:
        return False

    notice.title = title
    notice.content = content
    db.session.commit()
    return True


def delete_notice(notice_id: int) -> bool:
    """
    删除公告

    Args:
        notice_id: 公告ID

    Returns:
        bool: 是否成功
    """
    notice = Notice.query.get(notice_id)
    if not notice:
        return False

    db.session.delete(notice)
    db.session.commit()
    return True


def get_latest_notices(limit: int = 5) -> List[Notice]:
    """
    获取最新的N条公告

    Args:
        limit: 数量

    Returns:
        List[Notice]: 公告列表
    """
    return Notice.query.order_by(Notice.create_time.desc()).limit(limit).all()

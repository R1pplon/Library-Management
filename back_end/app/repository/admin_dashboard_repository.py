from app import db
from app.models.audit_log import AuditLog
from app.models.book import Book
from app.models.publisher import Publisher
from app.models.category import Category
from app.models.borrow_record import BorrowRecord
from app.models.user import User
from typing import List, Optional, Tuple
from sqlalchemy import func


def get_publisher_stats() -> List[dict]:
    """
    获取出版社统计（图书数量排行）
    """
    result = db.session.query(
        Publisher.name,
        func.count(Book.id).label('count')
    ).join(Book, Publisher.id == Book.publisher_id).group_by(
        Publisher.id, Publisher.name
    ).order_by(func.count(Book.id).desc()).all()

    return [{"name": r[0], "count": r[1]} for r in result]


def get_book_status_stats() -> List[dict]:
    """
    获取图书状态统计（饼图数据）
    """
    result = db.session.query(
        Book.status,
        func.count(Book.id).label('count')
    ).group_by(Book.status).all()

    status_map = {0: "未借出", 1: "已借出", 2: "挂失"}
    return [
        {"value": r[1], "name": status_map.get(r[0], str(r[0]))}
        for r in result
    ]


def get_category_stats() -> List[dict]:
    """
    获取分类统计
    """
    result = db.session.query(
        Category.name,
        func.count(Book.id).label('count')
    ).join(Book, Category.id == Book.category_id).group_by(
        Category.id, Category.name
    ).order_by(func.count(Book.id).desc()).all()

    return [{"name": r[0], "count": r[1]} for r in result]


def get_borrow_top10() -> List[dict]:
    """
    获取借阅排行榜前10
    """
    result = db.session.query(
        Book.title,
        func.count(BorrowRecord.id).label('count')
    ).join(BorrowRecord, Book.id == BorrowRecord.book_id).group_by(
        Book.id, Book.title
    ).order_by(func.count(BorrowRecord.id).desc()).limit(10).all()

    return [{"title": r[0], "count": r[1]} for r in result]


def get_score_top10() -> List[dict]:
    """
    获取评分排行榜前10
    """
    books = Book.query.filter(Book.score.isnot(None)).order_by(
        Book.score.desc()
    ).limit(10).all()

    return [{"title": b.title, "score": float(b.score)} for b in books]


def get_audit_logs_paginated(page: int = 1, size: int = 10, username: Optional[str] = None) -> Tuple[List[AuditLog], int]:
    """
    分页查询审计日志

    Args:
        page: 页码，默认1
        size: 每页条数，默认10
        username: 用户名筛选

    Returns:
        (logs, total) 日志列表和总数
    """
    query = AuditLog.query

    if username:
        query = query.filter(AuditLog.username.like(f'%{username}%'))

    pagination = query.order_by(AuditLog.operation_time.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def create_audit_log(username: str, operation_type: str, operator: str, event_info: str) -> AuditLog:
    """
    创建审计日志

    Args:
        username: 操作用户名
        operation_type: 操作类型
        operator: 操作人
        event_info: 操作详情

    Returns:
        AuditLog: 创建的日志对象
    """
    from datetime import datetime

    log = AuditLog(
        username=username,
        operation_type=operation_type,
        operation_time=datetime.now(),
        operator=operator,
        event_info=event_info
    )
    db.session.add(log)
    db.session.commit()
    return log


def get_dashboard_stats() -> dict:
    """
    获取大屏统计数据
    """
    return {
        "publisher_stats": get_publisher_stats(),
        "book_status_pie": get_book_status_stats(),
        "category_stats": get_category_stats(),
        "borrow_top10": get_borrow_top10(),
        "score_top10": get_score_top10()
    }

from app import db
from app.models.borrow_record import BorrowRecord
from app.models.book import Book
from app.models.user import User
from typing import List, Optional, Tuple
from datetime import datetime


def get_all_borrows_paginated(
    page: int = 1,
    size: int = 10,
    status: Optional[int] = None,
    username: Optional[str] = None
) -> Tuple[List[BorrowRecord], int]:
    """
    分页查询所有借阅记录

    Args:
        page: 页码，默认1
        size: 每页条数，默认10
        status: 状态筛选（0-未到期，1-逾期，2-已归还）
        username: 用户名筛选

    Returns:
        (records, total) 记录列表和总数
    """
    query = BorrowRecord.query

    if status is not None:
        query = query.filter_by(status=status)

    if username:
        query = query.join(User).filter(User.username.like(f'%{username}%'))

    pagination = query.order_by(BorrowRecord.borrow_time.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def admin_update_borrow_return(record_id: int) -> bool:
    """
    管理员确认归还

    Args:
        record_id: 借阅记录ID

    Returns:
        bool: 是否成功
    """
    record = BorrowRecord.query.get(record_id)
    if not record:
        return False

    if record.status == 2:
        return False  # 已归还

    # 更新借阅记录状态为已归还
    record.status = 2
    record.return_time = datetime.now()

    # 更新图书状态为未借出
    book = Book.query.get(record.book_id)
    if book:
        book.status = 0

    db.session.commit()
    return True


def admin_mark_borrow_loss(record_id: int) -> bool:
    """
    管理员标记挂失

    Args:
        record_id: 借阅记录ID

    Returns:
        bool: 是否成功
    """
    record = BorrowRecord.query.get(record_id)
    if not record:
        return False

    if record.status == 2:
        return False  # 已归还

    # 更新借阅记录状态为已归还（挂失也算归还）
    record.status = 2
    record.return_time = datetime.now()

    # 更新图书状态为挂失
    book = Book.query.get(record.book_id)
    if book:
        book.status = 2

    db.session.commit()
    return True


def update_overdue_status():
    """
    更新逾期借阅记录状态（定时任务调用）
    将超过应还时间且未归还的记录状态更新为逾期
    """
    now = datetime.now()
    BorrowRecord.query.filter(
        BorrowRecord.status == 0,
        BorrowRecord.due_time < now
    ).update({"status": 1})
    db.session.commit()

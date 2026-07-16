from app import db
from app.models.borrow_record import BorrowRecord
from app.models.book import Book
from typing import List, Optional
from datetime import datetime, timedelta


def create_borrow_record(user_id: int, book_id: int, borrow_time: datetime, due_time: datetime) -> BorrowRecord:
    """创建借阅记录"""
    record = BorrowRecord(
        user_id=user_id,
        book_id=book_id,
        borrow_time=borrow_time,
        due_time=due_time,
        return_time=None,
        status=0
    )
    db.session.add(record)
    db.session.commit()
    return record


def get_borrow_record_by_id(record_id: int) -> Optional[BorrowRecord]:
    """根据ID获取借阅记录"""
    return BorrowRecord.query.get(record_id)


def get_borrow_records_by_user(
    user_id: int,
    page: int = 1,
    size: int = 10,
    status: Optional[int] = None
) -> tuple[List[BorrowRecord], int]:
    """
    获取用户的借阅记录（分页）

    Args:
        user_id: 用户ID
        page: 页码，默认1
        size: 每页条数，默认10
        status: 状态筛选（0-未到期，1-逾期，2-已归还），None表示查询所有

    Returns:
        (records, total) 记录列表和总数
    """
    query = BorrowRecord.query.filter_by(user_id=user_id)

    if status is not None:
        query = query.filter_by(status=status)

    # 分页
    pagination = query.order_by(BorrowRecord.borrow_time.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def get_borrow_record_by_user_and_book(user_id: int, book_id: int, status: int = 0) -> Optional[BorrowRecord]:
    """获取用户指定图书的未还借阅记录"""
    return BorrowRecord.query.filter_by(
        user_id=user_id,
        book_id=book_id,
        status=status
    ).first()


def update_borrow_status(record_id: int, status: int, return_time: Optional[datetime] = None) -> bool:
    """更新借阅记录状态"""
    record = BorrowRecord.query.get(record_id)
    if not record:
        return False

    record.status = status
    if return_time:
        record.return_time = return_time

    db.session.commit()
    return True


def get_book_by_id(book_id: int) -> Optional[Book]:
    """根据ID获取图书"""
    return Book.query.get(book_id)


def update_book_status(book_id: int, status: int) -> bool:
    """更新图书状态"""
    book = Book.query.get(book_id)
    if not book:
        return False

    book.status = status
    db.session.commit()
    return True


def get_active_borrow_count(user_id: int) -> int:
    """获取用户当前未归还的借阅数量"""
    return BorrowRecord.query.filter_by(
        user_id=user_id,
        status=0
    ).count()

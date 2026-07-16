from typing import Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.models import BorrowRecord


class BorrowRecordForAdminDTO(BaseDTO):
    """管理员借阅记录 DTO（包含用户和图书信息）"""
    record_id: int
    user: Optional[dict] = None
    book: Optional[dict] = None
    borrow_time: Optional[datetime] = None
    due_time: Optional[datetime] = None
    return_time: Optional[datetime] = None
    status: Optional[int] = None

    def __init__(
        self,
        record_id: int,
        user: Optional[dict] = None,
        book: Optional[dict] = None,
        borrow_time: Optional[datetime] = None,
        due_time: Optional[datetime] = None,
        return_time: Optional[datetime] = None,
        status: Optional[int] = None
    ):
        self.record_id = record_id
        self.user = user
        self.book = book
        self.borrow_time = borrow_time
        self.due_time = due_time
        self.return_time = return_time
        self.status = status

    @classmethod
    def from_model(cls, record: BorrowRecord) -> 'BorrowRecordForAdminDTO':
        """从 BorrowRecord 模型创建 DTO"""
        user_dict = None
        if record.user:
            user_dict = {
                "user_id": record.user.id,
                "username": record.user.username
            }

        book_dict = None
        if record.book:
            book_dict = {
                "book_id": record.book.id,
                "title": record.book.title,
                "isbn": record.book.isbn,
                "cover_url": record.book.cover_url
            }

        return cls(
            record_id=record.id,
            user=user_dict,
            book=book_dict,
            borrow_time=record.borrow_time,
            due_time=record.due_time,
            return_time=record.return_time,
            status=record.status
        )

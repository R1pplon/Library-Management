from typing import Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.dto.book_dto import BookDTO
from app.models import BorrowRecord, Book


class BookInRecordDTO(BaseDTO):
    """借阅记录中的图书简化 DTO"""
    book_id: int
    title: str
    cover_url: Optional[str] = None
    isbn: Optional[str] = None
    authors: Optional[list] = None
    score: Optional[float] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        cover_url: Optional[str] = None,
        isbn: Optional[str] = None,
        authors: Optional[list] = None,
        score: Optional[float] = None
    ):
        self.book_id = book_id
        self.title = title
        self.cover_url = cover_url
        self.isbn = isbn
        self.authors = authors
        self.score = score

    @classmethod
    def from_book_model(cls, book: Book) -> 'BookInRecordDTO':
        """从 Book 模型创建简化 DTO"""
        authors = None
        if book.authors:
            authors = [{"author_id": a.id, "name": a.name} for a in book.authors]

        return cls(
            book_id=book.id,
            title=book.title,
            cover_url=book.cover_url,
            isbn=book.isbn,
            authors=authors,
            score=float(book.score) if book.score else None
        )


class BorrowRecordDTO(BaseDTO):
    """借阅记录 DTO"""
    record_id: int
    book: Optional[BookInRecordDTO] = None
    borrow_time: Optional[datetime] = None
    due_time: Optional[datetime] = None
    return_time: Optional[datetime] = None
    status: Optional[int] = None

    def __init__(
        self,
        record_id: int,
        book: Optional[BookInRecordDTO] = None,
        borrow_time: Optional[datetime] = None,
        due_time: Optional[datetime] = None,
        return_time: Optional[datetime] = None,
        status: Optional[int] = None
    ):
        self.record_id = record_id
        self.book = book
        self.borrow_time = borrow_time
        self.due_time = due_time
        self.return_time = return_time
        self.status = status

    @classmethod
    def from_model(cls, record: BorrowRecord) -> 'BorrowRecordDTO':
        """从 BorrowRecord 模型创建 DTO"""
        book_dto = None
        if record.book:
            book_dto = BookInRecordDTO.from_book_model(record.book)

        return cls(
            record_id=record.id,
            book=book_dto,
            borrow_time=record.borrow_time,
            due_time=record.due_time,
            return_time=record.return_time,
            status=record.status
        )

    @classmethod
    def create_result(cls, record: BorrowRecord) -> dict:
        """创建借阅申请结果的字典（用于返回创建的借阅记录信息）"""
        return {
            "record_id": record.id,
            "book_id": record.book_id,
            "borrow_time": record.borrow_time.isoformat() if record.borrow_time else None,
            "due_time": record.due_time.isoformat() if record.due_time else None
        }

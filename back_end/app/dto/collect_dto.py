from typing import Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.dto.book_dto import BookDTO
from app.models import BookCollect, Book


class BookInCollectDTO(BaseDTO):
    """收藏记录中的图书 DTO"""
    book_id: int
    title: str
    cover_url: Optional[str] = None
    isbn: Optional[str] = None
    authors: Optional[list] = None
    score: Optional[float] = None
    price: Optional[float] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        cover_url: Optional[str] = None,
        isbn: Optional[str] = None,
        authors: Optional[list] = None,
        score: Optional[float] = None,
        price: Optional[float] = None
    ):
        self.book_id = book_id
        self.title = title
        self.cover_url = cover_url
        self.isbn = isbn
        self.authors = authors
        self.score = score
        self.price = price

    @classmethod
    def from_book_model(cls, book: Book) -> 'BookInCollectDTO':
        """从 Book 模型创建 DTO"""
        authors = None
        if book.authors:
            authors = [{"author_id": a.id, "name": a.name} for a in book.authors]

        return cls(
            book_id=book.id,
            title=book.title,
            cover_url=book.cover_url,
            isbn=book.isbn,
            authors=authors,
            score=float(book.score) if book.score else None,
            price=float(book.price) if book.price else None
        )


class BookCollectDTO(BaseDTO):
    """图书收藏 DTO"""
    collect_id: int
    book: Optional[BookInCollectDTO] = None
    collect_time: Optional[datetime] = None

    def __init__(
        self,
        collect_id: int,
        book: Optional[BookInCollectDTO] = None,
        collect_time: Optional[datetime] = None
    ):
        self.collect_id = collect_id
        self.book = book
        self.collect_time = collect_time

    @classmethod
    def from_model(cls, collect: BookCollect) -> 'BookCollectDTO':
        """从 BookCollect 模型创建 DTO"""
        book_dto = None
        if collect.book:
            book_dto = BookInCollectDTO.from_book_model(collect.book)

        return cls(
            collect_id=collect.id,
            book=book_dto,
            collect_time=collect.collect_time
        )

    @classmethod
    def create_result(cls, collect: BookCollect) -> dict:
        """创建收藏添加结果的字典"""
        return {
            "collect_id": collect.id,
            "book_id": collect.book_id,
            "collect_time": collect.collect_time.isoformat() if collect.collect_time else None
        }

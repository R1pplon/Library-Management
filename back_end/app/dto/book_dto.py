from typing import List, Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.models import Book, Publisher, Author, Category


class PublisherWithTimeDTO(BaseDTO):
    """出版社 DTO（包含创建时间）"""
    publisher_id: int
    name: str
    create_time: Optional[datetime] = None

    def __init__(self, publisher_id: int, name: str, create_time: Optional[datetime] = None):
        self.publisher_id = publisher_id
        self.name = name
        self.create_time = create_time

    @classmethod
    def from_model(cls, publisher: Publisher) -> 'PublisherWithTimeDTO':
        """从 Publisher 模型创建 DTO"""
        return cls(
            publisher_id=publisher.id,
            name=publisher.name,
            create_time=publisher.create_time
        )


class AuthorWithDescDTO(BaseDTO):
    """作者 DTO（包含描述）"""
    author_id: int
    name: str
    description: Optional[str] = None

    def __init__(self, author_id: int, name: str, description: Optional[str] = None):
        self.author_id = author_id
        self.name = name
        self.description = description

    @classmethod
    def from_model(cls, author: Author) -> 'AuthorWithDescDTO':
        """从 Author 模型创建 DTO"""
        return cls(
            author_id=author.id,
            name=author.name,
            description=author.description
        )


class CategoryWithDescDTO(BaseDTO):
    """分类 DTO（包含描述）"""
    category_id: int
    name: str
    description: Optional[str] = None

    def __init__(self, category_id: int, name: str, description: Optional[str] = None):
        self.category_id = category_id
        self.name = name
        self.description = description

    @classmethod
    def from_model(cls, category: Category) -> 'CategoryWithDescDTO':
        """从 Category 模型创建 DTO"""
        return cls(
            category_id=category.id,
            name=category.name,
            description=category.description
        )


class PublisherDTO(BaseDTO):
    """出版社 DTO"""
    publisher_id: int
    name: str

    def __init__(self, publisher_id: int, name: str):
        self.publisher_id = publisher_id
        self.name = name

    @classmethod
    def from_model(cls, publisher: Publisher) -> 'PublisherDTO':
        """从 Publisher 模型创建 DTO"""
        return cls(
            publisher_id=publisher.id,
            name=publisher.name
        )


class AuthorDTO(BaseDTO):
    """作者 DTO"""
    author_id: int
    name: str
    description: Optional[str] = None

    def __init__(self, author_id: int, name: str, description: Optional[str] = None):
        self.author_id = author_id
        self.name = name
        self.description = description

    @classmethod
    def from_model(cls, author: Author) -> 'AuthorDTO':
        """从 Author 模型创建 DTO"""
        return cls(
            author_id=author.id,
            name=author.name,
            description=author.description
        )


class CategoryDTO(BaseDTO):
    """分类 DTO"""
    category_id: int
    name: str

    def __init__(self, category_id: int, name: str):
        self.category_id = category_id
        self.name = name

    @classmethod
    def from_model(cls, category: Category) -> 'CategoryDTO':
        """从 Category 模型创建 DTO"""
        return cls(
            category_id=category.id,
            name=category.name
        )


class BookDTO(BaseDTO):
    """图书 DTO"""
    book_id: int
    title: str
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
    price: Optional[float] = None
    score: Optional[float] = None
    status: Optional[int] = None
    publisher: Optional[PublisherDTO] = None
    category: Optional[CategoryDTO] = None
    authors: Optional[List[AuthorDTO]] = None
    create_time: Optional[datetime] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        isbn: Optional[str] = None,
        cover_url: Optional[str] = None,
        price: Optional[float] = None,
        score: Optional[float] = None,
        status: Optional[int] = None,
        publisher: Optional[PublisherDTO] = None,
        category: Optional[CategoryDTO] = None,
        authors: Optional[List[AuthorDTO]] = None,
        create_time: Optional[datetime] = None
    ):
        self.book_id = book_id
        self.title = title
        self.isbn = isbn
        self.cover_url = cover_url
        self.price = price
        self.score = score
        self.status = status
        self.publisher = publisher
        self.category = category
        self.authors = authors
        self.create_time = create_time

    @classmethod
    def from_model(cls, book: Book) -> 'BookDTO':
        """从 Book 模型创建完整 DTO"""
        publisher_dto = PublisherDTO.from_model(book.publisher) if book.publisher else None
        category_dto = CategoryDTO.from_model(book.category) if book.category else None
        authors_dto = [AuthorDTO.from_model(a) for a in book.authors] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            status=book.status,
            publisher=publisher_dto,
            category=category_dto,
            authors=authors_dto,
            create_time=book.create_time
        )

    @classmethod
    def from_model_with_details(cls, book: Book) -> 'BookDTO':
        """从 Book 模型创建完整 DTO（带作者详情，用于公开接口）"""
        publisher_dto = PublisherDTO.from_model(book.publisher) if book.publisher else None
        category_dto = CategoryDTO.from_model(book.category) if book.category else None
        authors_dto = [AuthorDTO.from_model(a) for a in book.authors] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            status=book.status,
            publisher=publisher_dto,
            category=category_dto,
            authors=authors_dto,
            create_time=book.create_time
        )

    @classmethod
    def minimal(cls, book: Book) -> 'BookDTO':
        """创建最小化图书 DTO（仅包含基本字段）"""
        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None
        )

    @classmethod
    def with_authors(cls, book: Book) -> 'BookDTO':
        """创建带作者信息的图书 DTO"""
        authors_dto = [AuthorDTO.from_model(a) for a in book.authors] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            authors=authors_dto
        )


class BookForAdminListDTO(BaseDTO):
    """管理员图书列表 DTO"""
    book_id: int
    title: str
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
    price: Optional[float] = None
    score: Optional[float] = None
    status: Optional[int] = None
    publisher: Optional[dict] = None
    category: Optional[dict] = None
    authors: Optional[List[dict]] = None
    create_time: Optional[datetime] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        isbn: Optional[str] = None,
        cover_url: Optional[str] = None,
        price: Optional[float] = None,
        score: Optional[float] = None,
        status: Optional[int] = None,
        publisher: Optional[dict] = None,
        category: Optional[dict] = None,
        authors: Optional[List[dict]] = None,
        create_time: Optional[datetime] = None
    ):
        self.book_id = book_id
        self.title = title
        self.isbn = isbn
        self.cover_url = cover_url
        self.price = price
        self.score = score
        self.status = status
        self.publisher = publisher
        self.category = category
        self.authors = authors
        self.create_time = create_time

    @classmethod
    def from_model(cls, book: Book) -> 'BookForAdminListDTO':
        """从 Book 模型创建 DTO"""
        publisher_dict = {
            "publisher_id": book.publisher_id,
            "name": book.publisher.name if book.publisher else None
        } if book.publisher else None

        category_dict = {
            "category_id": book.category_id,
            "name": book.category.name if book.category else None
        } if book.category else None

        authors_list = [
            {"author_id": author.id, "name": author.name}
            for author in book.authors
        ] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            status=book.status,
            publisher=publisher_dict,
            category=category_dict,
            authors=authors_list,
            create_time=book.create_time
        )


class BookForPublicListDTO(BaseDTO):
    """公开接口图书列表 DTO"""
    book_id: int
    title: str
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
    price: Optional[float] = None
    score: Optional[float] = None
    status: Optional[int] = None
    publisher: Optional[dict] = None
    category: Optional[dict] = None
    authors: Optional[List[dict]] = None
    create_time: Optional[datetime] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        isbn: Optional[str] = None,
        cover_url: Optional[str] = None,
        price: Optional[float] = None,
        score: Optional[float] = None,
        status: Optional[int] = None,
        publisher: Optional[dict] = None,
        category: Optional[dict] = None,
        authors: Optional[List[dict]] = None,
        create_time: Optional[datetime] = None
    ):
        self.book_id = book_id
        self.title = title
        self.isbn = isbn
        self.cover_url = cover_url
        self.price = price
        self.score = score
        self.status = status
        self.publisher = publisher
        self.category = category
        self.authors = authors
        self.create_time = create_time

    @classmethod
    def from_model(cls, book: Book) -> 'BookForPublicListDTO':
        """从 Book 模型创建 DTO"""
        publisher_dict = {
            "publisher_id": book.publisher_id,
            "name": book.publisher.name if book.publisher else None
        } if book.publisher else None

        category_dict = {
            "category_id": book.category_id,
            "name": book.category.name if book.category else None
        } if book.category else None

        authors_list = [
            {"author_id": author.id, "name": author.name}
            for author in book.authors
        ] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            status=book.status,
            publisher=publisher_dict,
            category=category_dict,
            authors=authors_list,
            create_time=book.create_time
        )


class BookForPublicDetailDTO(BaseDTO):
    """公开接口图书详情 DTO"""
    book_id: int
    title: str
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
    price: Optional[float] = None
    score: Optional[float] = None
    status: Optional[int] = None
    publisher: Optional[dict] = None
    category: Optional[dict] = None
    authors: Optional[List[dict]] = None
    create_time: Optional[datetime] = None

    def __init__(
        self,
        book_id: int,
        title: str,
        isbn: Optional[str] = None,
        cover_url: Optional[str] = None,
        price: Optional[float] = None,
        score: Optional[float] = None,
        status: Optional[int] = None,
        publisher: Optional[dict] = None,
        category: Optional[dict] = None,
        authors: Optional[List[dict]] = None,
        create_time: Optional[datetime] = None
    ):
        self.book_id = book_id
        self.title = title
        self.isbn = isbn
        self.cover_url = cover_url
        self.price = price
        self.score = score
        self.status = status
        self.publisher = publisher
        self.category = category
        self.authors = authors
        self.create_time = create_time

    @classmethod
    def from_model(cls, book: Book) -> 'BookForPublicDetailDTO':
        """从 Book 模型创建 DTO"""
        publisher_dict = {
            "publisher_id": book.publisher_id,
            "name": book.publisher.name if book.publisher else None
        } if book.publisher else None

        category_dict = {
            "category_id": book.category_id,
            "name": book.category.name if book.category else None
        } if book.category else None

        authors_list = [
            {"author_id": author.id, "name": author.name, "description": author.description}
            for author in book.authors
        ] if book.authors else None

        return cls(
            book_id=book.id,
            title=book.title,
            isbn=book.isbn,
            cover_url=book.cover_url,
            price=float(book.price) if book.price else None,
            score=float(book.score) if book.score else None,
            status=book.status,
            publisher=publisher_dict,
            category=category_dict,
            authors=authors_list,
            create_time=book.create_time
        )

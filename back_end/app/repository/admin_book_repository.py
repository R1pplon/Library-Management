from app import db
from app.models.book import Book
from app.models.author import Author
from app.models.publisher import Publisher
from app.models.category import Category
from typing import List, Optional, Tuple
from datetime import datetime


def get_books_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None, status: Optional[int] = None) -> Tuple[List[Book], int]:
    """
    分页查询图书列表

    Args:
        page: 页码，默认1
        size: 每页条数，默认10
        keyword: 搜索关键词，匹配图书标题或ISBN
        status: 状态筛选（0未借出，1已借出，2挂失）

    Returns:
        (books, total) 图书列表和总数
    """
    query = Book.query

    if keyword:
        query = query.filter(
            db.or_(
                Book.title.like(f'%{keyword}%'),
                Book.isbn.like(f'%{keyword}%')
            )
        )

    if status is not None:
        query = query.filter_by(status=status)

    pagination = query.order_by(Book.id.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def get_book_detail_by_id(book_id: int) -> Optional[Book]:
    """根据ID获取图书详情"""
    return Book.query.get(book_id)


def create_book(
    title: str,
    isbn: Optional[str],
    publisher_id: Optional[int],
    category_id: Optional[int],
    author_ids: Optional[List[int]],
    price: Optional[float],
    cover_url: Optional[str],
    score: Optional[float],
    status: int = 0
) -> Book:
    """
    创建图书

    Args:
        title: 图书标题
        isbn: ISBN
        publisher_id: 出版社ID
        category_id: 分类ID
        author_ids: 作者ID列表
        price: 价格
        cover_url: 封面URL
        score: 评分
        status: 状态

    Returns:
        Book: 创建的图书对象
    """
    book = Book(
        title=title,
        isbn=isbn,
        publisher_id=publisher_id,
        category_id=category_id,
        price=price,
        cover_url=cover_url,
        score=score,
        status=status,
        create_time=datetime.now()
    )

    db.session.add(book)
    db.session.commit()

    # 关联作者
    if author_ids:
        for author_id in author_ids:
            author = Author.query.get(author_id)
            if author:
                book.authors.append(author)
        db.session.commit()

    return book


def update_book(
    book_id: int,
    title: Optional[str] = None,
    isbn: Optional[str] = None,
    publisher_id: Optional[int] = None,
    category_id: Optional[int] = None,
    author_ids: Optional[List[int]] = None,
    price: Optional[float] = None,
    cover_url: Optional[str] = None,
    score: Optional[float] = None,
    status: Optional[int] = None
) -> bool:
    """
    更新图书信息

    Args:
        book_id: 图书ID
        title: 图书标题
        isbn: ISBN
        publisher_id: 出版社ID
        category_id: 分类ID
        author_ids: 作者ID列表
        price: 价格
        cover_url: 封面URL
        score: 评分
        status: 状态

    Returns:
        bool: 是否成功
    """
    book = Book.query.get(book_id)
    if not book:
        return False

    if title is not None:
        book.title = title
    if isbn is not None:
        book.isbn = isbn
    if publisher_id is not None:
        book.publisher_id = publisher_id
    if category_id is not None:
        book.category_id = category_id
    if price is not None:
        book.price = price
    if cover_url is not None:
        book.cover_url = cover_url
    if score is not None:
        book.score = score
    if status is not None:
        book.status = status

    # 更新作者关联
    if author_ids is not None:
        book.authors.clear()
        for author_id in author_ids:
            author = Author.query.get(author_id)
            if author:
                book.authors.append(author)

    db.session.commit()
    return True


def delete_book(book_id: int) -> bool:
    """
    删除图书

    Args:
        book_id: 图书ID

    Returns:
        bool: 是否成功
    """
    book = Book.query.get(book_id)
    if not book:
        return False

    db.session.delete(book)
    db.session.commit()
    return True


def get_book_by_isbn(isbn: str) -> Optional[Book]:
    """根据ISBN获取图书"""
    return Book.query.filter_by(isbn=isbn).first()


def get_all_publishers() -> List[Publisher]:
    """获取所有出版社列表"""
    return Publisher.query.all()


def get_all_categories() -> List[Category]:
    """获取所有分类列表"""
    return Category.query.all()


def get_all_authors() -> List[Author]:
    """获取所有作者列表"""
    return Author.query.all()


def api_get_books_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None, category_id: Optional[int] = None) -> Tuple[List[Book], int]:
    """
    API分页查询图书列表（支持分类筛选）
    """
    query = Book.query

    if keyword:
        query = query.filter(
            db.or_(
                Book.title.like(f'%{keyword}%'),
                Book.isbn.like(f'%{keyword}%')
            )
        )

    # 分类筛选（在内存中过滤，因为已获取数据）
    pagination = query.order_by(Book.id.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    books = pagination.items
    # 如果指定了category_id，需要在结果中过滤
    if category_id is not None:
        books = [b for b in books if b.category_id == category_id]
        total = len(books)
    else:
        total = pagination.total

    return books, total

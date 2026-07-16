from app.repository.admin_book_repository import (
    get_books_paginated,
    get_book_detail_by_id,
    create_book,
    update_book,
    delete_book,
    get_book_by_isbn,
    get_all_publishers,
    get_all_categories,
    get_all_authors
)
from app.repository.borrow_record_repository import get_borrow_record_by_user_and_book
from app.dto.book_dto import BookDTO, BookForAdminListDTO, PublisherDTO, AuthorDTO, CategoryDTO
from app.dto.response_dto import PagedResponseDTO, BookOptionsDTO
from typing import Tuple, Optional, Dict, Any, List


def admin_get_books_service(page: int, size: int, keyword: Optional[str] = None, status: Optional[int] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员分页查询图书列表
    """
    books, total = get_books_paginated(page, size, keyword, status)

    # 使用 DTO 构建响应数据
    items = [BookForAdminListDTO.from_model(book) for book in books]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_book_service(
    title: str,
    isbn: Optional[str],
    publisher_id: Optional[int],
    category_id: Optional[int],
    author_ids: Optional[List[int]],
    price: Optional[float],
    cover_url: Optional[str],
    score: Optional[float]
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员新增图书
    """
    # 1. 验证必填项
    if not title:
        return None, "图书标题不能为空"

    # 2. 验证ISBN是否重复
    if isbn:
        existing = get_book_by_isbn(isbn)
        if existing:
            return None, "ISBN已存在"

    # 3. 创建图书
    try:
        book = create_book(
            title=title,
            isbn=isbn,
            publisher_id=publisher_id,
            category_id=category_id,
            author_ids=author_ids,
            price=price,
            cover_url=cover_url,
            score=score,
            status=0
        )

        return {
            "id": book.id,
            "title": book.title
        }, None
    except Exception as e:
        return None, f"创建图书失败: {str(e)}"


def admin_update_book_service(
    book_id: int,
    title: Optional[str],
    isbn: Optional[str],
    publisher_id: Optional[int],
    category_id: Optional[int],
    author_ids: Optional[List[int]],
    price: Optional[float],
    cover_url: Optional[str],
    score: Optional[float],
    status: Optional[int]
) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员编辑图书
    """
    # 1. 验证图书是否存在
    book = get_book_detail_by_id(book_id)
    if not book:
        return None, "图书不存在"

    # 2. 验证ISBN是否重复（如果修改了ISBN）
    if isbn and isbn != book.isbn:
        existing = get_book_by_isbn(isbn)
        if existing and existing.id != book_id:
            return None, "ISBN已被其他图书使用"

    # 3. 更新图书
    if update_book(
        book_id=book_id,
        title=title,
        isbn=isbn,
        publisher_id=publisher_id,
        category_id=category_id,
        author_ids=author_ids,
        price=price,
        cover_url=cover_url,
        score=score,
        status=status
    ):
        return "更新成功", None

    return None, "更新失败"


def admin_delete_book_service(book_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员删除图书
    """
    # 1. 验证图书是否存在
    book = get_book_detail_by_id(book_id)
    if not book:
        return None, "图书不存在"

    # 2. 检查图书是否被借出
    if book.status == 1:
        return None, "图书已被借出，无法删除"

    # 3. 删除图书
    if delete_book(book_id):
        return "删除成功", None

    return None, "删除失败"


def admin_get_book_options_service() -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    获取图书管理所需的下拉选项数据（出版社、分类、作者）
    """
    # 使用 DTO 构建响应数据
    publishers = [PublisherDTO.from_model(p).to_dict() for p in get_all_publishers()]
    categories = [CategoryDTO.from_model(c).to_dict() for c in get_all_categories()]
    authors = [AuthorDTO.from_model(a).to_dict() for a in get_all_authors()]

    book_options = BookOptionsDTO(
        publishers=publishers,
        categories=categories,
        authors=authors
    )

    return book_options.to_dict(), None

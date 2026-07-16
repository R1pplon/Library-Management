from app.repository.admin_book_repository import get_books_paginated, get_book_detail_by_id, api_get_books_paginated
from app.dto.book_dto import BookForPublicListDTO, BookForPublicDetailDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any


def api_get_books_service(page: int, size: int, keyword: Optional[str] = None, category_id: Optional[int] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    公开接口：分页查询图书列表
    """
    books, total = api_get_books_paginated(page, size, keyword, category_id)

    # 使用 DTO 构建响应数据
    items = [BookForPublicListDTO.from_model(book) for book in books]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def api_get_book_detail_service(book_id: int) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    公开接口：获取图书详情
    """
    book = get_book_detail_by_id(book_id)
    if not book:
        return None, "图书不存在"

    # 使用 DTO 构建响应数据
    book_dto = BookForPublicDetailDTO.from_model(book)
    return book_dto.to_dict(), None

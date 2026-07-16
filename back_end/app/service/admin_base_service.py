# /app/service/admin_base_service.py
from flask_jwt_extended import get_jwt_identity
from app.repository.admin_base_repository import (
    get_publishers_paginated, get_publisher_by_id, create_publisher,
    update_publisher, delete_publisher, get_publisher_by_name,
    get_authors_paginated, get_author_by_id, create_author,
    update_author, delete_author, get_author_book_count,
    get_categories_paginated, get_category_by_id, create_category,
    update_category, delete_category, get_category_by_name
)
from app.dto.book_dto import PublisherWithTimeDTO, AuthorWithDescDTO, CategoryWithDescDTO
from app.dto.response_dto import PagedResponseDTO
from app.service.admin_dashboard_service import update_audit_logs_service
from app.service.base_service import BaseService
from typing import Tuple, Optional, Dict, Any
from datetime import datetime


# ==================== 出版社管理 ====================

def admin_get_publishers_service(page: int, size: int, keyword: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员分页查询出版社列表"""
    publishers, total = get_publishers_paginated(page, size, keyword)

    # 使用 DTO 构建响应数据
    items = [PublisherWithTimeDTO.from_model(p) for p in publishers]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_publisher_service(name: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员新增出版社"""
    user_id = get_jwt_identity()
    update_audit_logs_service(
        user_id=user_id,
        operation_type="新增出版社",
        event_info=f"新增出版社: {name}"
    )
    return BaseService.create_service(
        entity_name="出版社",
        name_field="name",
        id_field="publisher_id",
        create_func=lambda: create_publisher(name=name),
        check_duplicate_func=get_publisher_by_name
    )


def admin_update_publisher_service(publisher_id: int, name: str) -> Tuple[Optional[str], Optional[str]]:
    """管理员编辑出版社"""
    return BaseService.update_service(
        entity_name="出版社",
        get_by_id_func=get_publisher_by_id,
        entity_id=publisher_id,
        check_duplicate_func=lambda n: get_publisher_by_name(n),
        update_func=update_publisher,
        name=name
    )


def admin_delete_publisher_service(publisher_id: int) -> Tuple[Optional[str], Optional[str]]:
    """管理员删除出版社"""
    from app.models.book import Book
    return BaseService.delete_service(
        entity_name="出版社",
        get_by_id_func=get_publisher_by_id,
        entity_id=publisher_id,
        check_related_func=lambda pid: Book.query.filter_by(publisher_id=pid).count(),
        delete_func=delete_publisher
    )


# ==================== 作者管理 ====================

def admin_get_authors_service(page: int, size: int, keyword: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员分页查询作者列表"""
    authors, total = get_authors_paginated(page, size, keyword)

    # 使用 DTO 构建响应数据
    items = [AuthorWithDescDTO.from_model(a) for a in authors]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_author_service(name: str, description: Optional[str]) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员新增作者"""
    return BaseService.create_service(
        entity_name="作者",
        name_field="name",
        id_field="author_id",
        create_func=lambda: create_author(name=name, description=description)
    )


def admin_update_author_service(author_id: int, name: str, description: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
    """管理员编辑作者"""
    return BaseService.update_service(
        entity_name="作者",
        get_by_id_func=get_author_by_id,
        entity_id=author_id,
        update_func=lambda aid, **kw: update_author(aid, name, description),
        name=name
    )


def admin_delete_author_service(author_id: int) -> Tuple[Optional[str], Optional[str]]:
    """管理员删除作者"""
    return BaseService.delete_service(
        entity_name="作者",
        get_by_id_func=get_author_by_id,
        entity_id=author_id,
        check_related_func=get_author_book_count,
        delete_func=delete_author
    )


# ==================== 分类管理 ====================

def admin_get_categories_service(page: int, size: int, keyword: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员分页查询分类列表"""
    categories, total = get_categories_paginated(page, size, keyword)

    # 使用 DTO 构建响应数据
    items = [CategoryWithDescDTO.from_model(c) for c in categories]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_category_service(name: str, description: Optional[str]) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """管理员新增分类"""
    return BaseService.create_service(
        entity_name="分类",
        name_field="name",
        id_field="category_id",
        create_func=lambda: create_category(name=name, description=description),
        check_duplicate_func=get_category_by_name
    )


def admin_update_category_service(category_id: int, name: str, description: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
    """管理员编辑分类"""
    return BaseService.update_service(
        entity_name="分类",
        get_by_id_func=get_category_by_id,
        entity_id=category_id,
        check_duplicate_func=lambda n: get_category_by_name(n),
        update_func=lambda cid, **kw: update_category(cid, name, description),
        name=name
    )


def admin_delete_category_service(category_id: int) -> Tuple[Optional[str], Optional[str]]:
    """管理员删除分类"""
    from app.models.book import Book
    return BaseService.delete_service(
        entity_name="分类",
        get_by_id_func=get_category_by_id,
        entity_id=category_id,
        check_related_func=lambda cid: Book.query.filter_by(category_id=cid).count(),
        delete_func=delete_category
    )

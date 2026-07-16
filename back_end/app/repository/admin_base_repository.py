#  /app/repository/admin_base_repository.py
from app.models.publisher import Publisher
from app.models.author import Author
from app.models.category import Category
from app.repository.base_repository import BaseRepository
from typing import List, Optional, Tuple
from datetime import datetime


# 通用仓储实例
publisher_repo = BaseRepository(Publisher)
author_repo = BaseRepository(Author)
category_repo = BaseRepository(Category)


# ==================== 出版社管理 ====================

def get_publishers_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None) -> Tuple[List[Publisher], int]:
    """分页查询出版社列表"""
    return publisher_repo.get_paginated(page, size, keyword, "name")


def get_publisher_by_id(publisher_id: int) -> Optional[Publisher]:
    """根据ID获取出版社"""
    return publisher_repo.get_by_id(publisher_id)


def create_publisher(name: str) -> Publisher:
    """创建出版社"""
    return publisher_repo.create(name=name)


def update_publisher(publisher_id: int, name: str) -> bool:
    """更新出版社"""
    return publisher_repo.update(publisher_id, name=name)


def delete_publisher(publisher_id: int) -> bool:
    """删除出版社"""
    return publisher_repo.delete(publisher_id)


def get_publisher_by_name(name: str) -> Optional[Publisher]:
    """根据名称获取出版社"""
    return publisher_repo.get_by_name(name)


# ==================== 作者管理 ====================

def get_authors_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None) -> Tuple[List[Author], int]:
    """分页查询作者列表"""
    return author_repo.get_paginated(page, size, keyword, "name")


def get_author_by_id(author_id: int) -> Optional[Author]:
    """根据ID获取作者"""
    return author_repo.get_by_id(author_id)


def create_author(name: str, description: Optional[str]) -> Author:
    """创建作者"""
    return author_repo.create(name=name, description=description)


def update_author(author_id: int, name: str, description: Optional[str]) -> bool:
    """更新作者"""
    return author_repo.update(author_id, name=name, description=description)


def delete_author(author_id: int) -> bool:
    """删除作者"""
    return author_repo.delete(author_id)


# ==================== 分类管理 ====================

def get_categories_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None) -> Tuple[List[Category], int]:
    """分页查询分类列表"""
    return category_repo.get_paginated(page, size, keyword, "name")


def get_category_by_id(category_id: int) -> Optional[Category]:
    """根据ID获取分类"""
    return category_repo.get_by_id(category_id)


def create_category(name: str, description: Optional[str]) -> Category:
    """创建分类"""
    return category_repo.create(name=name, description=description)


def update_category(category_id: int, name: str, description: Optional[str]) -> bool:
    """更新分类"""
    return category_repo.update(category_id, name=name, description=description)


def delete_category(category_id: int) -> bool:
    """删除分类"""
    return category_repo.delete(category_id)


def get_category_by_name(name: str) -> Optional[Category]:
    """根据名称获取分类"""
    return category_repo.get_by_name(name)


# ==================== 关联检查 ====================

def get_author_book_count(author_id: int) -> int:
    """获取作者关联的图书数量"""
    from app.models.book import book_author
    from app import db
    return db.session.query(book_author).filter_by(author_id=author_id).count()

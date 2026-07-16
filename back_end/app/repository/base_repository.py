# app/repository/base_repository.py
from typing import List, Optional, Type, Any
from app import db


class BaseRepository:
    """通用CRUD仓储基类"""

    def __init__(self, model: Type[Any]):
        self.model = model

    def get_paginated(
        self,
        page: int = 1,
        size: int = 10,
        keyword: Optional[str] = None,
        keyword_field: Optional[str] = None
    ) -> tuple[List[Any], int]:
        """分页查询"""
        query = self.model.query

        if keyword and keyword_field:
            if hasattr(self.model, keyword_field):
                query = query.filter(
                    getattr(self.model, keyword_field).like(f'%{keyword}%')
                )

        pagination = query.order_by(self.model.id.desc()).paginate(
            page=page, per_page=size, error_out=False
        )
        return pagination.items, pagination.total

    def get_by_id(self, entity_id: int) -> Optional[Any]:
        """根据ID获取"""
        return self.model.query.get(entity_id)

    def get_by_name(self, name: str, name_field: str = "name") -> Optional[Any]:
        """根据名称获取"""
        if hasattr(self.model, name_field):
            return self.model.query.filter_by(**{name_field: name}).first()
        return None

    def create(self, **kwargs) -> Any:
        """创建"""
        entity = self.model(**kwargs)
        db.session.add(entity)
        db.session.commit()
        return entity

    def update(self, entity_id: int, **kwargs) -> bool:
        """更新"""
        entity = self.model.query.get(entity_id)
        if not entity:
            return False
        for key, value in kwargs.items():
            if value is not None and hasattr(entity, key):
                setattr(entity, key, value)
        db.session.commit()
        return True

    def delete(self, entity_id: int) -> bool:
        """删除"""
        entity = self.model.query.get(entity_id)
        if not entity:
            return False
        db.session.delete(entity)
        db.session.commit()
        return True

    def check_related_exists(self, entity_id: int, foreign_key: str) -> int:
        """检查关联数据数量"""
        from app.models.book import Book
        if foreign_key == "publisher_id":
            return Book.query.filter_by(publisher_id=entity_id).count()
        elif foreign_key == "category_id":
            return Book.query.filter_by(category_id=entity_id).count()
        return 0

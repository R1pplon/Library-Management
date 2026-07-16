from typing import Callable, Tuple, Optional, Dict, Any, Type


class BaseService:
    """通用业务逻辑基类"""

    @staticmethod
    def get_list_service(
        get_paginated_func: Callable,
        page: int,
        size: int,
        keyword: Optional[str] = None,
        serializer: Callable = lambda x: {"id": x.id, "name": x.name}
    ) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
        """通用列表查询服务"""
        items, total = get_paginated_func(page, size, keyword)
        return {"total": total, "items": [serializer(item) for item in items]}, None

    @staticmethod
    def create_service(
        entity_name: str,
        name_field: str = "name",
        id_field: str = "id",
        check_duplicate_func: Optional[Callable] = None,
        create_func: Optional[Callable] = None,
        **kwargs
    ) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
        """通用创建服务"""
        if check_duplicate_func and check_duplicate_func(kwargs.get(name_field)):
            return None, f"{entity_name}名称已存在"

        try:
            entity = create_func(**kwargs) if create_func else None
            if entity:
                result = {id_field: entity.id, "name": entity.name}
                return result, None
            return None, "创建失败"
        except Exception as e:
            return None, f"创建{entity_name}失败: {str(e)}"

    @staticmethod
    def update_service(
        entity_name: str,
        get_by_id_func: Callable,
        entity_id: int,
        check_duplicate_func: Optional[Callable] = None,
        update_func: Optional[Callable] = None,
        **kwargs
    ) -> Tuple[Optional[str], Optional[str]]:
        """通用更新服务"""
        entity = get_by_id_func(entity_id)
        if not entity:
            return None, f"{entity_name}不存在"

        if check_duplicate_func:
            existing = check_duplicate_func(kwargs.get("name"))
            if existing and existing.id != entity_id:
                return None, f"{entity_name}名称已被使用"

        result = update_func(entity_id, **kwargs) if update_func else None
        if result:
            return "更新成功", None
        return None, "更新失败"

    @staticmethod
    def delete_service(
        entity_name: str,
        get_by_id_func: Callable,
        entity_id: int,
        check_related_func: Optional[Callable] = None,
        delete_func: Optional[Callable] = None
    ) -> Tuple[Optional[str], Optional[str]]:
        """通用删除服务"""
        entity = get_by_id_func(entity_id)
        if not entity:
            return None, f"{entity_name}不存在"

        if check_related_func:
            count = check_related_func(entity_id)
            if count > 0:
                return None, f"该{entity_name}关联了{count}条数据，无法删除"

        result = delete_func(entity_id) if delete_func else None
        if result:
            return "删除成功", None
        return None, "删除失败"

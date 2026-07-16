from typing import TypeVar, Generic, List, Optional, Any
from app.dto.base_dto import BaseDTO


T = TypeVar('T')


class PagedResponseDTO(BaseDTO, Generic[T]):
    """分页响应 DTO"""
    total: int
    items: List[T]

    def __init__(self, total: int, items: List[T]):
        self.total = total
        self.items = items

    def to_dict(self) -> dict:
        """转换为字典"""
        items_dicts = []
        for item in self.items:
            if isinstance(item, BaseDTO):
                items_dicts.append(item.to_dict())
            else:
                items_dicts.append(item)

        return {
            "total": self.total,
            "items": items_dicts
        }

    @classmethod
    def from_dtos(cls, total: int, dtos: List[T]) -> 'PagedResponseDTO':
        """从 DTO 列表创建分页响应"""
        return cls(total=total, items=dtos)


class LoginResponseDTO(BaseDTO):
    """登录响应 DTO"""
    token: str
    user_info: dict

    def __init__(self, token: str, user_info: dict):
        self.token = token
        self.user_info = user_info


class RegisterResponseDTO(BaseDTO):
    """注册响应 DTO"""
    user_id: int
    username: str
    email: str

    def __init__(self, user_id: int, username: str, email: str):
        self.user_id = user_id
        self.username = username
        self.email = email


class BookOptionsDTO(BaseDTO):
    """图书选项响应 DTO（出版社、分类、作者）"""
    publishers: List[dict]
    categories: List[dict]
    authors: List[dict]

    def __init__(self, publishers: List[dict], categories: List[dict], authors: List[dict]):
        self.publishers = publishers
        self.categories = categories
        self.authors = authors

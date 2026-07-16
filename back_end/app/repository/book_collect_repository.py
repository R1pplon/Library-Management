from app import db
from app.models.book_collect import BookCollect
from typing import List, Optional, Tuple
from datetime import datetime


def create_book_collect(user_id: int, book_id: int) -> BookCollect:
    """创建收藏记录"""
    collect = BookCollect(
        user_id=user_id,
        book_id=book_id,
        collect_time=datetime.now()
    )
    db.session.add(collect)
    db.session.commit()
    return collect


def get_book_collect_by_id(collect_id: int) -> Optional[BookCollect]:
    """根据ID获取收藏记录"""
    return BookCollect.query.get(collect_id)


def delete_book_collect(collect_id: int) -> bool:
    """删除收藏记录"""
    collect = BookCollect.query.get(collect_id)
    if not collect:
        return False

    db.session.delete(collect)
    db.session.commit()
    return True


def get_collects_by_user(
    user_id: int,
    page: int = 1,
    size: int = 10,
    keyword: Optional[str] = None
) -> Tuple[List[BookCollect], int]:
    """
    获取用户的收藏列表（分页）

    Args:
        user_id: 用户ID
        page: 页码，默认1
        size: 每页条数，默认10
        keyword: 搜索关键词，匹配图书标题或作者名称

    Returns:
        (collects, total) 收藏列表和总数
    """
    query = BookCollect.query.filter_by(user_id=user_id)

    # 关键词搜索
    if keyword:
        from app.models.book import Book
        query = query.join(Book).filter(
            (Book.title.like(f'%{keyword}%')) |
            (Book.isbn.like(f'%{keyword}%'))
        )

    # 分页，按收藏时间倒序
    pagination = query.order_by(BookCollect.collect_time.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total


def is_book_collected(user_id: int, book_id: int) -> bool:
    """检查图书是否已被用户收藏"""
    return BookCollect.query.filter_by(
        user_id=user_id,
        book_id=book_id
    ).first() is not None


def get_book_collect_by_user_and_book(user_id: int, book_id: int) -> Optional[BookCollect]:
    """获取用户对指定图书的收藏记录"""
    return BookCollect.query.filter_by(
        user_id=user_id,
        book_id=book_id
    ).first()

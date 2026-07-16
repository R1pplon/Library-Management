from flask_jwt_extended import get_jwt_identity
from app.repository.user_repository import get_user_by_id, get_role_for_user, update_user_profile
from app.repository.borrow_record_repository import (
    create_borrow_record, get_borrow_record_by_id,
    get_borrow_records_by_user, get_borrow_record_by_user_and_book,
    update_borrow_status, get_book_by_id, update_book_status,
    get_active_borrow_count
)
from app.repository.book_collect_repository import (
    create_book_collect, get_book_collect_by_id, delete_book_collect,
    get_collects_by_user, is_book_collected, get_book_collect_by_user_and_book
)
from app.dto.user_dto import UserDTO
from app.dto.borrow_dto import BorrowRecordDTO, BookInRecordDTO
from app.dto.collect_dto import BookCollectDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any, List
from datetime import datetime, timedelta
from app import db

# 借阅期限：30天
BORROW_DAYS = 30
# 用户最大借阅数量
MAX_BORROW_COUNT = 5


def get_user_profile_service() -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    获取当前用户详细信息
    """
    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)

    if not user:
        return None, "用户不存在"

    user_dto = UserDTO.from_model(user, include_roles=True)
    return user_dto.to_dict(), None


def update_user_profile_service(email: str = None, description: str = None) -> Tuple[Optional[str], Optional[str]]:
    """
    修改个人信息
    """
    user_id = get_jwt_identity()

    # 验证邮箱格式
    if email is not None:
        if not email or '@' not in email:
            return None, "邮箱格式不正确"

        # 检查邮箱是否被其他用户使用
        from app.repository.user_repository import get_user_by_email
        existing_user = get_user_by_email(email)
        if existing_user and existing_user.id != int(user_id):
            return None, "该邮箱已被其他用户使用"

    # 验证描述长度
    if description is not None and len(description) > 255:
        return None, "描述长度不能超过255个字符"

    success = update_user_profile(int(user_id), email, description)
    if not success:
        return None, "用户不存在"

    return "个人信息更新成功", None


def get_borrow_records_service(page: int = 1, size: int = 10, status: int = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    我的借阅记录
    """
    user_id = get_jwt_identity()

    # 状态筛选验证
    if status is not None and status not in [0, 1, 2]:
        return None, "状态参数无效"

    records, total = get_borrow_records_by_user(int(user_id), page, size, status)

    # 使用 DTO 构建响应数据
    items = [BorrowRecordDTO.from_model(record) for record in records]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def create_borrow_service(book_id: int) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    发起借阅申请
    """
    user_id = get_jwt_identity()

    # 1. 检查图书是否存在
    book = get_book_by_id(book_id)
    if not book:
        return None, "图书不存在"

    # 2. 检查图书状态（0-未借出，1-已借出，2-挂失）
    if book.status != 0:
        return None, "该图书当前不可借阅"

    # 3. 检查用户是否已借阅该书且未归还
    existing_record = get_borrow_record_by_user_and_book(int(user_id), book_id, status=0)
    if existing_record:
        return None, "您已借阅该书且尚未归还"

    # 4. 检查用户借阅数量限制
    active_count = get_active_borrow_count(int(user_id))
    if active_count >= MAX_BORROW_COUNT:
        return None, f"您当前借阅数量已达上限（{MAX_BORROW_COUNT}本），请先归还部分图书"

    # 5. 创建借阅记录
    now = datetime.now()
    due_time = now + timedelta(days=BORROW_DAYS)

    try:
        # 创建借阅记录
        record = create_borrow_record(int(user_id), book_id, now, due_time)

        # 更新图书状态为已借出
        update_book_status(book_id, 1)

        # 使用 DTO 返回结果
        return BorrowRecordDTO.create_result(record), None
    except Exception as e:
        return None, f"借阅失败: {str(e)}"


def apply_return_service(record_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    申请归还图书
    """
    user_id = get_jwt_identity()

    # 1. 检查借阅记录是否存在
    record = get_borrow_record_by_id(record_id)
    if not record:
        return None, "借阅记录不存在"

    # 2. 检查是否是当前用户的借阅记录
    if record.user_id != int(user_id):
        return None, "无权操作此借阅记录"

    # 3. 检查借阅状态
    if record.status == 2:
        return None, "该图书已归还"

    # 注意：用户申请归还只是标记，实际归还由管理员确认
    # 这里可以根据业务需求实现具体逻辑
    # 当前实现：返回成功提示，管理员需要确认
    return "归还申请已提交，请等待管理员确认", None


def get_collects_service(page: int = 1, size: int = 10, keyword: str = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    我的收藏列表
    """
    user_id = get_jwt_identity()

    collects, total = get_collects_by_user(
        int(user_id), page, size, keyword
    )

    # 使用 DTO 构建响应数据
    items = [BookCollectDTO.from_model(collect) for collect in collects]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def add_collect_service(book_id: int) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    添加收藏
    """
    user_id = get_jwt_identity()

    # 1. 检查图书是否存在
    book = get_book_by_id(book_id)
    if not book:
        return None, "图书不存在"

    # 2. 检查是否已收藏
    if is_book_collected(int(user_id), book_id):
        return None, "您已收藏该书"

    # 3. 创建收藏记录
    try:
        collect = create_book_collect(int(user_id), book_id)
        # 使用 DTO 返回结果
        return BookCollectDTO.create_result(collect), None
    except Exception as e:
        return None, f"收藏失败: {str(e)}"


def delete_collect_service(collect_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    取消收藏
    """
    user_id = get_jwt_identity()

    # 1. 检查收藏记录是否存在
    collect = get_book_collect_by_id(collect_id)
    if not collect:
        return None, "收藏记录不存在"

    # 2. 检查是否是当前用户的收藏
    if collect.user_id != int(user_id):
        return None, "无权操作此收藏记录"

    # 3. 删除收藏
    success = delete_book_collect(collect_id)
    if not success:
        return None, "删除失败"

    return "取消收藏成功", None

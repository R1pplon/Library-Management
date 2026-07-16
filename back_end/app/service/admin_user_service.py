from passlib.hash import pbkdf2_sha256
from flask_jwt_extended import get_jwt_identity
from app.repository.user_repository import (
    get_user_by_username,
    get_user_by_email,
    create_admin_user,
    get_users_paginated,
    get_user_by_id,
    update_user,
    delete_user,
    set_user_status,
    get_role_for_user,
    get_all_roles,
    get_role_by_id
)
from app.dto.user_dto import UserDTO, RoleDTO
from app.dto.response_dto import PagedResponseDTO
from typing import Tuple, Optional, Dict, Any, List


def admin_get_users_service(page: int, size: int, keyword: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员分页查询用户列表
    """
    users, total = get_users_paginated(page, size, keyword)

    # 使用 DTO 构建响应数据
    items = [UserDTO.from_model_with_role_name(user, get_role_for_user(user.id)) for user in users]
    paged_response = PagedResponseDTO.from_dtos(total, items)

    return paged_response.to_dict(), None


def admin_create_user_service(username: str, password: str, email: str, role_id: int) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    管理员新增用户
    """
    # 1. 验证用户名是否存在
    if get_user_by_username(username):
        return None, "用户名已存在"

    # 2. 验证邮箱是否存在
    if get_user_by_email(email):
        return None, "邮箱已被注册"

    # 3. 验证输入数据
    if not username or not password or not email:
        return None, "请填写完整信息"

    if len(username) < 3 or len(username) > 50:
        return None, "用户名长度应为3-50个字符"

    if len(password) < 6:
        return None, "密码长度至少6位"

    # 4. 验证角色是否存在
    role = get_role_by_id(role_id)
    if not role:
        return None, "角色不存在"

    # 5. 密码加密
    hashed_password = pbkdf2_sha256.hash(password)

    # 6. 创建用户
    try:
        user = create_admin_user(
            username=username,
            hashed_password=hashed_password,
            email=email,
            role_id=role_id,
            description=role.role_desc
        )

        # 返回结果
        return {
            "user_id": user.id,
            "username": user.username,
            "email": user.email
        }, None
    except Exception as e:
        return None, f"创建用户失败: {str(e)}"


def admin_update_user_service(user_id: int, email: Optional[str], description: Optional[str], role_id: Optional[int]) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员编辑用户信息
    """
    # 1. 验证用户是否存在
    user = get_user_by_id(user_id)
    if not user:
        return None, "用户不存在"

    # 2. 如果修改邮箱，验证邮箱是否已被其他用户使用
    if email and email != user.email:
        existing = get_user_by_email(email)
        if existing and existing.id != user_id:
            return None, "邮箱已被其他用户使用"

    # 3. 验证角色是否存在（如果指定了角色）
    if role_id is not None:
        role = get_role_by_id(role_id)
        if not role:
            return None, "角色不存在"

    # 4. 更新用户
    if update_user(user_id, email, description, role_id):
        return "更新成功", None

    return None, "更新失败"


def admin_delete_user_service(user_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员删除用户
    """
    # 1. 验证用户是否存在
    user = get_user_by_id(user_id)
    if not user:
        return None, "用户不存在"

    # 2. 不允许删除自己
    current_user_id = get_jwt_identity()
    if int(current_user_id) == user_id:
        return None, "不能删除自己的账户"

    # 3. 删除用户
    if delete_user(user_id):
        return "删除成功", None

    return None, "删除失败"


def admin_disable_user_service(user_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员禁用用户
    """
    # 1. 验证用户是否存在
    user = get_user_by_id(user_id)
    if not user:
        return None, "用户不存在"

    # 2. 不允许禁用自己
    current_user_id = get_jwt_identity()
    if int(current_user_id) == user_id:
        return None, "不能禁用自己"

    # 3. 检查用户状态
    if user.status == 0:
        return None, "用户已被禁用"

    # 4. 禁用用户
    if set_user_status(user_id, 0):
        return "禁用成功", None

    return None, "禁用失败"


def admin_enable_user_service(user_id: int) -> Tuple[Optional[str], Optional[str]]:
    """
    管理员启用用户
    """
    # 1. 验证用户是否存在
    user = get_user_by_id(user_id)
    if not user:
        return None, "用户不存在"

    # 2. 检查用户状态
    if user.status == 1:
        return None, "用户已启用"

    # 3. 启用用户
    if set_user_status(user_id, 1):
        return "启用成功", None

    return None, "启用失败"


def admin_get_roles_service() -> Tuple[Optional[List[Dict[str, Any]]], Optional[str]]:
    """
    获取所有角色列表
    """
    roles = get_all_roles()
    # 使用 DTO 构建响应数据
    items = [RoleDTO.from_model(role) for role in roles]
    return [item.to_dict() for item in items], None

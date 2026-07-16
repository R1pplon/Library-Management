from app import db
from app.models.user import User
from app.models.role import Role
from datetime import datetime
from typing import List, Optional, Tuple

def get_user_by_username(username):
    return User.query.filter_by(username=username).first()

def get_user_by_email(email):
    return User.query.filter_by(email=email).first()

def create_user(username, hashed_password, email, status=1, description="普通用户"):
    user = User(
        username=username,
        password=hashed_password,
        email=email,
        status=status,
        description=description,
        register_time=datetime.now(),
        last_login_time=None
    )

    db.session.add(user)
    db.session.commit()

    # 为新用户分配普通用户角色
    # 根据数据库设计文档，role_id=2 为普通用户 (USER)
    role = Role.query.filter_by(role_name="USER").first()
    if role:
        user.roles.append(role)
        db.session.commit()

    return user

def create_admin_user(username, hashed_password, email, role_id: int, status=1, description="管理员"):
    """管理员创建用户，可指定角色"""
    user = User(
        username=username,
        password=hashed_password,
        email=email,
        status=status,
        description=description,
        register_time=datetime.now(),
        last_login_time=None
    )

    db.session.add(user)
    db.session.commit()

    # 分配指定角色
    role = Role.query.get(role_id)
    if role:
        user.roles.append(role)
        db.session.commit()

    return user

def get_user_by_id(user_id):
    return User.query.get(user_id)

def get_role_for_user(user_id):
    user = User.query.get(user_id)
    if user and user.roles:
        return user.roles[0]  # 返回第一个角色
    return None

def update_user_profile(user_id: int, email: str = None, description: str = None) -> bool:
    """更新用户个人信息"""
    user = User.query.get(user_id)
    if not user:
        return False

    if email is not None:
        user.email = email
    if description is not None:
        user.description = description

    db.session.commit()
    return True

# ==================== 管理员用户管理相关 ====================

def get_users_paginated(page: int = 1, size: int = 10, keyword: Optional[str] = None) -> Tuple[List[User], int]:
    """
    分页查询用户列表

    Args:
        page: 页码，默认1
        size: 每页条数，默认10
        keyword: 搜索关键词，匹配用户名或邮箱

    Returns:
        (users, total) 用户列表和总数
    """
    query = User.query

    if keyword:
        query = query.filter(
            db.or_(
                User.username.like(f'%{keyword}%'),
                User.email.like(f'%{keyword}%')
            )
        )

    pagination = query.order_by(User.id.desc()).paginate(
        page=page, per_page=size, error_out=False
    )

    return pagination.items, pagination.total

def update_user(user_id: int, email: Optional[str] = None, description: Optional[str] = None, role_id: Optional[int] = None) -> bool:
    """
    更新用户信息

    Args:
        user_id: 用户ID
        email: 邮箱
        description: 描述
        role_id: 角色ID

    Returns:
        bool: 是否成功
    """
    user = User.query.get(user_id)
    if not user:
        return False

    if email is not None:
        user.email = email
    if description is not None:
        user.description = description

    if role_id is not None:
        # 更新角色：先删除所有角色，再添加新角色
        user.roles.clear()
        role = Role.query.get(role_id)
        if role:
            user.roles.append(role)

    db.session.commit()
    return True

def delete_user(user_id: int) -> bool:
    """
    删除用户

    Args:
        user_id: 用户ID

    Returns:
        bool: 是否成功
    """
    user = User.query.get(user_id)
    if not user:
        return False

    db.session.delete(user)
    db.session.commit()
    return True

def set_user_status(user_id: int, status: int) -> bool:
    """
    设置用户状态

    Args:
        user_id: 用户ID
        status: 状态（1正常，0禁用）

    Returns:
        bool: 是否成功
    """
    user = User.query.get(user_id)
    if not user:
        return False

    user.status = status
    db.session.commit()
    return True

def get_all_roles() -> List[Role]:
    """获取所有角色列表"""
    return Role.query.all()

def get_role_by_id(role_id: int) -> Optional[Role]:
    """根据ID获取角色"""
    return Role.query.get(role_id)

from passlib.hash import pbkdf2_sha256
from flask_jwt_extended import create_access_token, get_jwt_identity
from app.repository.user_repository import get_user_by_username, get_user_by_email, create_user, get_role_for_user
from app.repository.auth_repository import update_last_login_time
from app.dto.user_dto import UserDTO
from app.dto.response_dto import LoginResponseDTO, RegisterResponseDTO
from typing import Tuple, Optional, Dict, Any


def login_service(username: str, password: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    用户登录服务
    """
    user = get_user_by_username(username)
    if not user:
        return None, "用户名或密码错误"

    if not pbkdf2_sha256.verify(password, user.password):
        return None, "用户名或密码错误"

    # 检查用户状态
    if user.status == 0:
        return None, "账户已被禁用"

    # 更新最后登录时间
    update_last_login_time(user.id)

    # 获取用户角色
    role = get_role_for_user(user.id)
    is_admin = role and role.role_name == "ADMIN" if role else False

    # 创建 JWT token
    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "username": user.username,
            "is_admin": is_admin
        }
    )

    # 构建响应
    login_response = LoginResponseDTO(
        token=token,
        user_info={
            "user_id": user.id,
            "username": user.username,
            "email": user.email,
            "status": user.status,
            "is_admin": is_admin,
            # "roles": [
                # {"id": 1, "role_name": "ADMIN", "role_desc": "管理员"}
            # ]
            "roles": [role.to_dict()] if role else [],
            "register_time": user.register_time.isoformat() if user.register_time else None,
            "last_login_time": user.last_login_time.isoformat() if user.last_login_time else None

        }
    )

    return login_response.to_dict(), None


def register_service(username: str, password: str, email: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    用户注册服务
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

    # 4. 密码加密
    hashed_password = pbkdf2_sha256.hash(password)

    # 5. 创建用户
    try:
        user = create_user(
            username=username,
            hashed_password=hashed_password,
            email=email,
            description="普通用户"
        )

        register_response = RegisterResponseDTO(
            user_id=user.id,
            username=user.username,
            email=user.email
        )
        return register_response.to_dict(), None
    except Exception as e:
        return None, f"注册失败: {str(e)}"


def get_current_user_service() -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """
    获取当前登录用户信息
    """
    from app.repository.user_repository import get_user_by_id
    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)

    if not user:
        return None, "用户不存在"

    role = get_role_for_user(user.id)
    user_dto = UserDTO.from_model_with_role_name(user, role)

    return user_dto.to_dict(), None


def change_password_service(old_password: str, new_password: str) -> Tuple[Optional[str], Optional[str]]:
    """
    修改当前用户密码
    """
    from app.repository.user_repository import get_user_by_id
    from app import db

    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)

    if not user:
        return None, "用户不存在"

    # 验证旧密码
    if not pbkdf2_sha256.verify(old_password, user.password):
        return None, "原密码错误"

    # 验证新密码
    if len(new_password) < 6:
        return None, "新密码长度至少6位"

    if old_password == new_password:
        return None, "新密码不能与原密码相同"

    # 更新密码
    user.password = pbkdf2_sha256.hash(new_password)
    db.session.commit()

    return "密码修改成功", None

from typing import List, Optional
from datetime import datetime
from app.dto.base_dto import BaseDTO
from app.models import User, Role


class RoleDTO(BaseDTO):
    """角色 DTO"""
    role_id: int
    role_name: str
    role_desc: Optional[str] = None

    def __init__(self, role_id: int, role_name: str, role_desc: Optional[str] = None):
        self.role_id = role_id
        self.role_name = role_name
        self.role_desc = role_desc

    @classmethod
    def from_model(cls, role: Role) -> 'RoleDTO':
        """从 Role 模型创建 DTO"""
        return cls(
            role_id=role.id,
            role_name=role.role_name,
            role_desc=role.role_desc
        )


class UserDTO(BaseDTO):
    """用户 DTO"""
    user_id: int
    username: str
    email: str
    status: int
    description: Optional[str] = None
    register_time: Optional[datetime] = None
    last_login_time: Optional[datetime] = None
    is_admin: bool = False
    role: Optional[RoleDTO] = None
    roles: Optional[List[RoleDTO]] = None

    def __init__(
        self,
        user_id: int,
        username: str,
        email: str,
        status: int,
        description: Optional[str] = None,
        register_time: Optional[datetime] = None,
        last_login_time: Optional[datetime] = None,
        is_admin: bool = False,
        role: Optional[RoleDTO] = None,
        roles: Optional[List[RoleDTO]] = None
    ):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.status = status
        self.description = description
        self.register_time = register_time
        self.last_login_time = last_login_time
        self.is_admin = is_admin
        self.role = role
        self.roles = roles

    @classmethod
    def from_model(cls, user: User, include_role: bool = False, include_roles: bool = False) -> 'UserDTO':
        """从 User 模型创建 DTO"""
        role_dto = None
        roles_dto = None
        is_admin = False

        if include_role and user.roles:
            for r in user.roles:
                if r.role_name == "ADMIN":
                    is_admin = True
                    role_dto = RoleDTO.from_model(r)
                    break
                elif role_dto is None:
                    role_dto = RoleDTO.from_model(r)

        if include_roles and user.roles:
            roles_dto = [RoleDTO.from_model(r) for r in user.roles]

        return cls(
            user_id=user.id,
            username=user.username,
            email=user.email,
            status=user.status,
            description=user.description,
            register_time=user.register_time,
            last_login_time=user.last_login_time,
            is_admin=is_admin,
            role=role_dto,
            roles=roles_dto
        )

    @classmethod
    def from_model_with_role_name(cls, user: User, role: Optional[Role] = None) -> 'UserDTO':
        """从 User 模型和 Role 对象创建 DTO（带 role_name）"""
        role_dto = RoleDTO.from_model(role) if role else None
        is_admin = role and role.role_name == "ADMIN"

        return cls(
            user_id=user.id,
            username=user.username,
            email=user.email,
            status=user.status,
            description=user.description,
            register_time=user.register_time,
            last_login_time=user.last_login_time,
            is_admin=is_admin,
            role=role_dto
        )

    @classmethod
    def minimal(cls, user: User) -> 'UserDTO':
        """创建最小化用户 DTO（仅包含基本字段）"""
        return cls(
            user_id=user.id,
            username=user.username,
            email=user.email,
            status=user.status,
            description=user.description,
            register_time=user.register_time,
            last_login_time=user.last_login_time
        )

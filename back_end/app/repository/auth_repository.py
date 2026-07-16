from app.repository.user_repository import get_user_by_username, get_user_by_email, create_user, get_role_for_user
from app import db
from datetime import datetime


def update_last_login_time(user_id):
    """更新用户最后登录时间"""
    from app.models.user import User
    user = User.query.get(user_id)
    if user:
        user.last_login_time = datetime.now()
        db.session.commit()
    return user

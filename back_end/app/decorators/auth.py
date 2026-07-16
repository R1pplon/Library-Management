from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt
from app.utils.response import ResponseUtil, ResponseCode


def auth_required(f):
    """需要登录"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        verify_jwt_in_request()
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """需要管理员权限"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        verify_jwt_in_request()
        claims = get_jwt()
        if not claims.get('is_admin'):
            return ResponseUtil.error(ResponseCode.FORBIDDEN, "需要管理员权限")
        return f(*args, **kwargs)
    return decorated_function

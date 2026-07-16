from flask import Blueprint, request, make_response
from flask_jwt_extended import jwt_required, set_access_cookies, unset_jwt_cookies
from app.service.auth_service import login_service, register_service, get_current_user_service, change_password_service
from app.decorators.auth import auth_required
from app.utils.response import ResponseUtil, ResponseCode
from datetime import timedelta

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    用户登录
    请求体:
    {
        "username": "string",
        "password": "string"
    }
    Token 会存储在 cookie 中，前端无需手动处理
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "用户名和密码不能为空")

    result, error = login_service(username, password)
    if error:
        return ResponseUtil.error(ResponseCode.UNAUTHORIZED, error)

    # 获取 token 并设置到 cookie
    token = result.get("token")
    user_info = result.get("user_info")

    response = make_response({
        "code": 200,
        "msg": "登录成功",
        "data": {
            "user_info": user_info
        }
    })
    set_access_cookies(response, token, max_age=timedelta(hours=1).total_seconds())

    return response


@auth_bp.route("/register", methods=["POST"])
def register():
    """
    用户注册
    请求体:
    {
        "username": "string",
        "password": "string",
        "email": "string"
    }
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not username or not password or not email:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "用户名、密码和邮箱均为必填项")

    result, error = register_service(username, password, email)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=result, msg="注册成功", code=201)


@auth_bp.route("/logout", methods=["POST"])
@auth_required
def logout():
    """
    用户登出
    清除 cookie 中的 token
    """
    response = make_response({
        "code": 200,
        "msg": "登出成功",
        "data": None
    })
    unset_jwt_cookies(response)
    return response


@auth_bp.route("/me", methods=["GET"])
@auth_required
def get_current_user():
    """
    获取当前登录用户信息
    """
    result, error = get_current_user_service()
    if error:
        return ResponseUtil.error(ResponseCode.NOT_FOUND, error)

    return ResponseUtil.success(data=result)


@auth_bp.route("/password", methods=["PUT"])
@auth_required
def change_password():
    """
    修改当前用户密码
    请求体:
    {
        "old_password": "string",
        "new_password": "string"
    }
    """
    data = request.get_json()

    if not data:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "请求体不能为空")

    old_password = data.get("old_password")
    new_password = data.get("new_password")

    if not old_password or not new_password:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, "旧密码和新密码不能为空")

    result, error = change_password_service(old_password, new_password)
    if error:
        return ResponseUtil.error(ResponseCode.BAD_REQUEST, error)

    return ResponseUtil.success(data=None, msg=result)

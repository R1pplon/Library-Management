from flask import jsonify
from typing import Any, Optional


class ResponseUtil:
    """响应工具类"""

    @staticmethod
    def success(code: int = 200, data: Any = None, msg: str = "Success"):
        """返回 JSON 格式的成功响应（Flask 专用）"""
        return jsonify({
            "code": code,
            "msg": msg,
            "data": data
        })

    @staticmethod
    def error(code: int = 400, msg: str = "Error", data: Any = None):
        """返回 JSON 格式的错误响应（Flask 专用）"""
        return jsonify({
            "code": code,
            "msg": msg,
            "data": data
        })


# 常用状态码
class ResponseCode:
    SUCCESS = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_ERROR = 500
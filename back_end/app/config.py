from datetime import timedelta


class Config:
    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:root@192.168.20.100:32768/library_management?charset=utf8mb4"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True


    JWT_COOKIE_CSRF_PROTECT = False
    JWT_SECRET_KEY = "library-secret-key"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    # Cookie 配置
    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_COOKIE_NAME = "access_token"
    JWT_COOKIE_SECURE = False
    JWT_COOKIE_HTTPONLY = True
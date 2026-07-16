from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.extensions import db, jwt
from app.controllers.auth_controller import auth_bp
from app.controllers.user_controller import user_bp

# 管理员模块蓝图
from app.controllers.admin_user_controller import admin_user_bp
from app.controllers.admin_book_controller import admin_book_bp
from app.controllers.admin_base_controller import admin_base_bp
from app.controllers.admin_borrow_controller import admin_borrow_bp
from app.controllers.admin_notice_controller import admin_notice_bp
from app.controllers.admin_dashboard_controller import admin_dashboard_bp

# 公开/通用模块蓝图
from app.controllers.api_book_controller import api_book_bp
from app.controllers.api_notice_controller import api_notice_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)

    # 配置 CORS，允许前端跨域访问
    CORS(app, resources={
        r"/*": {
            "origins": ["http://localhost:32769"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "supports_credentials": True
        }
    })

    # 注册蓝图
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(user_bp, url_prefix="/user")

    # 注册管理员模块蓝图
    app.register_blueprint(admin_user_bp)
    app.register_blueprint(admin_book_bp)
    app.register_blueprint(admin_base_bp)
    app.register_blueprint(admin_borrow_bp)
    app.register_blueprint(admin_notice_bp)
    app.register_blueprint(admin_dashboard_bp)

    # 注册公开/通用模块蓝图
    app.register_blueprint(api_book_bp)
    app.register_blueprint(api_notice_bp)

    return app

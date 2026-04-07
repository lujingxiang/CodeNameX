from flask import Flask
from.api.translate_api import translator_bp
from .api.accessCount_api import access_count_bp
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    # 在这里初始化 CORS，允许所有来源和 OPTIONS 请求
    CORS(app, supports_credentials=True)
    # 注册蓝图
    app.register_blueprint(translator_bp, url_prefix='/api')  # 给它加上统一的 URL 前缀
    app.register_blueprint(access_count_bp)


    return app

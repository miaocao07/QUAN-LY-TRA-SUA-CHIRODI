
from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Register routes
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.products import products_bp  # Thêm dòng này

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)  # Thêm dòng này

    return app

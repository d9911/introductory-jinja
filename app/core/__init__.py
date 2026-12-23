from datetime import datetime
from pathlib import Path

from flask import Flask

from app.blueprints import register_blueprints
from app.interfaces.api import init_api
from app.interfaces.cli import register_commands

from .config import Config
from .extensions import db, migrate

APP_DIR = Path(__file__).resolve().parent.parent


def create_app(config_class=Config):
    """Фабрика приложения Flask: здесь все части соединяются в одно приложение"""
    app = Flask(
        __name__,
        template_folder=APP_DIR / "templates",
        static_folder=APP_DIR / "static",
    )
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    init_api(app)
    register_blueprints(app)
    register_commands(app)
    app.context_processor(lambda: {"current_year": datetime.now().year})

    return app

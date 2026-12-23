# Этот файл содержит класс конфигурации приложения.
# Здесь задаются параметры подключения к базе данных, секретные ключи и
# другие настройки.
import os
from datetime import timedelta

from dotenv import load_dotenv

# До класса Config: он читает переменные окружения в момент загрузки файла
load_dotenv()


class Config:
    """Base configuration"""

    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-key-change-in-production"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask settings
    DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() == "true"

    # Без подсказок «возможно, вы имели в виду» в ответах 404
    RESTX_ERROR_404_HELP = False

    # Session settings
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)


class DevelopmentConfig(Config):
    """Development configuration"""

    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""

    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")


class TestingConfig(Config):
    """Testing configuration"""

    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}

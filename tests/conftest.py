import pytest

from app.core import create_app
from app.core.config import TestingConfig
from app.core.extensions import db
from app.infra.db.seed_data import seed_database


@pytest.fixture
def client():
    """Приложение с новой базой в памяти и начальными данными для каждого теста"""
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
        seed_database()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

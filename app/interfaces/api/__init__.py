"""REST API with Swagger: /api/..., the documentation is at /swagger/."""

from flask import Flask
from sqlalchemy.exc import IntegrityError

from . import categories, products, system, users
from .schemas import api

__all__ = ["init_api", "system"]

# Before init_app: this way every app that is created gets all the routes
for resources in (categories, products, users):
    api.add_namespace(resources.namespace)


@api.errorhandler(IntegrityError)
def handle_conflict(_error):
    """Запись с такими данными уже есть, например пользователь с тем же email"""
    return {"message": "Такая запись уже есть"}, 409


def init_api(app: Flask) -> None:
    api.init_app(app)

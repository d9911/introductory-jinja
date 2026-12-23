from flask import request
from flask_restx import Resource

from app.domain.entities import Category
from app.features.categories import services

from .schemas import categories_ns as namespace
from .schemas import category_create_model, category_model, category_update_model


def serialize(category: Category) -> dict:
    return {
        "id": category.id,
        "name": category.name,
        "description": category.description,
    }


@namespace.route("/")
class CategoriesList(Resource):
    @namespace.doc("list_categories")
    @namespace.marshal_list_with(category_model)
    def get(self):
        """Получить список всех категорий"""
        return [serialize(category) for category in services.get_all_categories()]

    @namespace.doc("create_category")
    @namespace.expect(category_create_model)
    @namespace.marshal_with(category_model, code=201)
    def post(self):
        """Создать новую категорию"""
        data = request.get_json()
        if not data.get("name"):
            namespace.abort(400, "Название категории обязательно")
        category = services.create_category(data["name"], data.get("description"))
        return serialize(category), 201


@namespace.route("/<int:category_id>")
@namespace.param("category_id", "ID категории")
@namespace.response(404, "Категория не найдена")
class CategoryDetail(Resource):
    @namespace.doc("get_category")
    @namespace.marshal_with(category_model)
    def get(self, category_id):
        """Получить категорию по ID"""
        category = services.get_category_by_id(category_id)
        if not category:
            namespace.abort(404, "Категория не найдена")
        return serialize(category)

    @namespace.doc("update_category")
    @namespace.expect(category_update_model)
    @namespace.marshal_with(category_model)
    def put(self, category_id):
        """Обновить категорию"""
        data = request.get_json()
        category = services.update_category(
            category_id, data.get("name"), data.get("description")
        )
        if not category:
            namespace.abort(404, "Категория не найдена")
        return serialize(category)

    @namespace.doc("delete_category")
    @namespace.response(204, "Категория удалена")
    def delete(self, category_id):
        """Удалить категорию"""
        if not services.delete_category(category_id):
            namespace.abort(404, "Категория не найдена")
        return "", 204

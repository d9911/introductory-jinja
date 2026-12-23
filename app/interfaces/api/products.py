from flask import request
from flask_restx import Resource

from app.domain.entities import Product
from app.features.products import services

from .schemas import product_create_model, product_model, product_update_model
from .schemas import products_ns as namespace


def serialize(product: Product) -> dict:
    return {
        "id": product.id,
        "name": product.name,
        "description": product.category,  # the table has no description of its own
        "price": product.price,
        "category_ids": [],
        "categories": [],
    }


@namespace.route("/")
class ProductsList(Resource):
    @namespace.doc("list_products")
    @namespace.marshal_list_with(product_model)
    def get(self):
        """Получить список всех товаров"""
        return [serialize(product) for product in services.get_all_products()]

    @namespace.doc("create_product")
    @namespace.expect(product_create_model)
    @namespace.marshal_with(product_model, code=201)
    def post(self):
        """Создать новый товар"""
        data = request.get_json()
        if not data.get("name"):
            namespace.abort(400, "Название товара обязательно")
        product = services.create_product(
            data["name"], data.get("description"), data["price"]
        )
        return serialize(product), 201


@namespace.route("/<int:product_id>")
@namespace.param("product_id", "ID товара")
@namespace.response(404, "Товар не найден")
class ProductDetail(Resource):
    @namespace.doc("get_product")
    @namespace.marshal_with(product_model)
    def get(self, product_id):
        """Получить товар по ID"""
        product = services.get_product_by_id(product_id)
        if not product:
            namespace.abort(404, "Товар не найден")
        return serialize(product)

    @namespace.doc("update_product")
    @namespace.expect(product_update_model)
    @namespace.marshal_with(product_model)
    def put(self, product_id):
        """Обновить товар"""
        data = request.get_json()
        product = services.update_product(
            product_id, data.get("name"), data.get("description"), data.get("price")
        )
        if not product:
            namespace.abort(404, "Товар не найден")
        return serialize(product)

    @namespace.doc("delete_product")
    @namespace.response(204, "Товар удален")
    def delete(self, product_id):
        """Удалить товар"""
        if not services.delete_product(product_id):
            namespace.abort(404, "Товар не найден")
        return "", 204

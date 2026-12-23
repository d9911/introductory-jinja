from flask import request
from flask_restx import Resource

from app.domain.entities import User
from app.features.users import services

from .schemas import user_model
from .schemas import users_ns as namespace


def serialize(user: User) -> dict:
    return {
        "id": user.id,
        "username": user.name,
        "email": user.email,
        "is_active": user.is_admin,  # the table has no is_active of its own
        "created_at": user.join_date,
    }


@namespace.route("/")
class UsersList(Resource):
    @namespace.doc("list_users")
    @namespace.marshal_list_with(user_model)
    def get(self):
        """Получить список всех пользователей"""
        return [serialize(user) for user in services.get_all_users()]

    @namespace.doc("create_user")
    @namespace.expect(user_model)
    @namespace.marshal_with(user_model, code=201)
    def post(self):
        """Создать нового пользователя"""
        data = request.get_json()
        if not data.get("username") or not data.get("email"):
            namespace.abort(400, "Имя пользователя и email обязательны")
        return serialize(services.create_user(data["username"], data["email"])), 201


@namespace.route("/<int:user_id>")
@namespace.param("user_id", "ID пользователя")
@namespace.response(404, "Пользователь не найден")
class UserDetail(Resource):
    @namespace.doc("get_user")
    @namespace.marshal_with(user_model)
    def get(self, user_id):
        """Получить пользователя по ID"""
        user = services.get_user_by_id(user_id)
        if not user:
            namespace.abort(404, "Пользователь не найден")
        return serialize(user)

    @namespace.doc("update_user")
    @namespace.expect(user_model)
    @namespace.marshal_with(user_model)
    def put(self, user_id):
        """Обновить пользователя"""
        data = request.get_json()
        user = services.update_user(
            user_id, data.get("username"), data.get("email"), data.get("is_active")
        )
        if not user:
            namespace.abort(404, "Пользователь не найден")
        return serialize(user)

    @namespace.doc("delete_user")
    @namespace.response(204, "Пользователь удален")
    def delete(self, user_id):
        """Удалить пользователя"""
        if not services.delete_user(user_id):
            namespace.abort(404, "Пользователь не найден")
        return "", 204

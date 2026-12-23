from datetime import datetime

from flask_restx import Resource

from app.features.categories.services import get_all_categories
from app.features.products.services import get_all_products
from app.features.users.services import get_all_users

from .schemas import api, success_model


@api.route("/health")
class HealthCheck(Resource):
    @api.doc("health_check")
    @api.marshal_with(success_model)
    def get(self):
        """Проверить состояние API"""
        return {
            "message": "API работает корректно",
            "data": {
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "version": "1.0.0",
            },
        }


@api.route("/stats")
class Stats(Resource):
    @api.doc("get_stats")
    @api.marshal_with(success_model)
    def get(self):
        """Получить статистику API"""
        return {
            "message": "Статистика получена",
            "data": {
                "categories_count": len(get_all_categories()),
                "products_count": len(get_all_products()),
                "users_count": len(get_all_users()),
                "timestamp": datetime.now().isoformat(),
            },
        }

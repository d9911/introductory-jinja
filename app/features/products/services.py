"""
Сервисы для работы с товарами
Содержит как класс ProductService для UI, так и функции для API
"""

from typing import List, Optional

from app.domain.entities import Product
from app.domain.interfaces import ProductRepository
from app.infra.db.repositories import SQLAlchemyProductRepository


class ProductService:
    """Service layer for products page business logic"""

    def __init__(self, product_repository: ProductRepository):
        self.product_repository = product_repository

    def get_all_products(self) -> List[Product]:
        """Get all products with business logic applied"""
        products = self.product_repository.get_all_products()

        # Business logic: sort products by rating (highest first)
        return sorted(products, key=lambda p: p.rating or 0, reverse=True)

    def get_products_by_category(self, category: str) -> List[Product]:
        """Get products by category"""
        return self.product_repository.get_products_by_category(category)

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID"""
        return self.product_repository.get_product_by_id(product_id)

    def get_available_categories(self) -> List[str]:
        """Get all available product categories"""
        products = self.product_repository.get_all_products()
        return list(dict.fromkeys(product.category for product in products))


product_repo: ProductRepository = SQLAlchemyProductRepository()


# Функции для REST API
def get_all_products() -> List[Product]:
    """Получить все товары"""
    return product_repo.get_all_products()


def get_product_by_id(product_id: int) -> Optional[Product]:
    """Получить товар по ID"""
    return product_repo.get_product_by_id(product_id)


def create_product(name: str, category: Optional[str], price: float) -> Product:
    """Создать новый товар"""
    return product_repo.create_product(name, category or "General", price)


def update_product(
    product_id: int,
    name: Optional[str] = None,
    category: Optional[str] = None,
    price: Optional[float] = None,
) -> Optional[Product]:
    """Обновить товар"""
    return product_repo.update_product(product_id, name, category, price)


def delete_product(product_id: int) -> bool:
    """Удалить товар"""
    return product_repo.delete_product(product_id)

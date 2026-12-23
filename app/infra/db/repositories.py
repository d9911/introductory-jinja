# Здесь реализуются репозитории — классы для доступа к данным в базе данных (CRUD-операции).
# Репозитории инкапсулируют работу с ORM и позволяют отделить
# бизнес-логику от деталей хранения данных.
import math
from datetime import datetime
from typing import List, Optional, Tuple

from app.core.extensions import db
from app.domain.entities import Category, Product, ProjectStats, TeamMember, User
from app.domain.interfaces import (
    CategoryRepository,
    ProductRepository,
    TeamRepository,
    UserRepository,
)

from .models import Category as CategoryModel
from .models import Product as ProductModel
from .models import User as UserModel


def _commit() -> None:
    """Commit, or leave a clean session behind when the database refuses"""
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise


def _save(model):
    db.session.add(model)
    _commit()
    return model.to_domain()


def _update(model_class, model_id: int, **changes):
    """Change only the given fields"""
    model = db.session.get(model_class, model_id)
    if model is None:
        return None
    for name, value in changes.items():
        if value is not None:
            setattr(model, name, value)
    _commit()
    return model.to_domain()


def _delete(model_class, model_id: int) -> bool:
    model = db.session.get(model_class, model_id)
    if model is None:
        return False
    db.session.delete(model)
    _commit()
    return True


class SQLAlchemyUserRepository(UserRepository):
    """SQLAlchemy implementation of UserRepository"""

    def get_current_user(self) -> User:
        """Get current user (mock implementation)"""
        # In a real app, this would get the user from session/token
        user_model = UserModel.query.filter_by(email="alice@example.com").first()
        if user_model:
            return user_model.to_domain()

        # Fallback to mock data
        return User(
            id=1,
            name="Alice",
            email="alice@example.com",
            is_admin=True,
            join_date=datetime(2024, 1, 15),
        )

    def get_all_users(self) -> List[User]:
        """Get all users"""
        return [user.to_domain() for user in UserModel.query.all()]

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        user = db.session.get(UserModel, user_id)
        return user.to_domain() if user else None

    def create_user(self, name: str, email: str) -> User:
        """Create a new user"""
        return _save(UserModel(name=name, email=email, is_admin=False))

    def update_user(
        self,
        user_id: int,
        name: Optional[str] = None,
        email: Optional[str] = None,
        is_admin: Optional[bool] = None,
    ) -> Optional[User]:
        """Update an existing user"""
        return _update(UserModel, user_id, name=name, email=email, is_admin=is_admin)

    def delete_user(self, user_id: int) -> bool:
        """Delete a user by ID"""
        return _delete(UserModel, user_id)


class SQLAlchemyProductRepository(ProductRepository):
    """SQLAlchemy implementation of ProductRepository"""

    def get_all_products(self) -> List[Product]:
        """Get all products"""
        products = ProductModel.query.all()
        return [product.to_domain() for product in products]

    def get_products_by_category(self, category: str) -> List[Product]:
        """Get products by category"""
        products = ProductModel.query.filter_by(category=category).all()
        return [product.to_domain() for product in products]

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID"""
        product = db.session.get(ProductModel, product_id)
        return product.to_domain() if product else None

    def create_product(self, name: str, category: str, price: float) -> Product:
        """Create a new product"""
        return _save(
            ProductModel(
                name=name, category=category, price=price, in_stock=True, rating=0.0
            )
        )

    def update_product(
        self,
        product_id: int,
        name: Optional[str] = None,
        category: Optional[str] = None,
        price: Optional[float] = None,
    ) -> Optional[Product]:
        """Update an existing product"""
        return _update(
            ProductModel, product_id, name=name, category=category, price=price
        )

    def delete_product(self, product_id: int) -> bool:
        """Delete a product by ID"""
        return _delete(ProductModel, product_id)


class SQLAlchemyCategoryRepository(CategoryRepository):
    """SQLAlchemy implementation of CategoryRepository with performance optimizations"""

    def get_all_categories(self) -> List[Category]:
        """Get all categories with optimized query"""
        # Получаем полные объекты модели для совместимости
        categories = CategoryModel.query.all()
        return [category.to_domain() for category in categories]

    def get_category_by_id(self, category_id: int) -> Optional[Category]:
        """Get category by ID with optimized query"""
        category = CategoryModel.query.filter_by(id=category_id).first()
        return category.to_domain() if category else None

    def create_category(self, name: str, description: Optional[str] = None) -> Category:
        """Create new category with optimized transaction"""
        try:
            category = CategoryModel(name=name, description=description)
            db.session.add(category)
            db.session.flush()  # Получаем ID без коммита
            db.session.commit()
            return category.to_domain()
        except Exception:
            db.session.rollback()
            raise

    def update_category(
        self,
        category_id: int,
        name: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Optional[Category]:
        """Update category with optimized query"""
        try:
            # Используем update для оптимизации
            update_data = {}
            if name is not None:
                update_data["name"] = name
            if description is not None:
                update_data["description"] = description

            if update_data:
                rows_updated = CategoryModel.query.filter_by(id=category_id).update(
                    update_data
                )
                if rows_updated > 0:
                    db.session.commit()
                    return self.get_category_by_id(category_id)
            return None
        except Exception:
            db.session.rollback()
            raise

    def delete_category(self, category_id: int) -> bool:
        """Delete category with optimized query"""
        try:
            rows_deleted = CategoryModel.query.filter_by(id=category_id).delete()
            if rows_deleted > 0:
                db.session.commit()
                return True
            return False
        except Exception:
            db.session.rollback()
            raise

    def get_categories_paginated(
        self, page: int = 1, per_page: int = 12
    ) -> Tuple[List[Category], int, int, int]:
        """
        Get categories with pagination and performance optimizations

        Args:
            page: Page number (starting from 1)
            per_page: Number of items per page

        Returns:
            Tuple[list_of_categories, total_count, current_page, total_pages]
        """
        # Подсчет общего количества
        total_count = CategoryModel.query.count()

        # Calculate total pages
        total_pages = math.ceil(total_count / per_page) if total_count > 0 else 1

        # Ensure page is within valid range
        page = max(1, min(page, total_pages))

        # Оптимизированный запрос с пагинацией
        offset = (page - 1) * per_page
        categories = CategoryModel.query.offset(offset).limit(per_page).all()

        # Convert to domain entities
        category_list = [category.to_domain() for category in categories]

        return category_list, total_count, page, total_pages


class MockTeamRepository(TeamRepository):
    """Mock implementation of TeamRepository"""

    def get_team_members(self) -> List[TeamMember]:
        """Get all team members"""
        return [
            TeamMember(
                name="Alice Johnson",
                role="Developer",
                skills=["Python", "Flask", "Jinja"],
            ),
            TeamMember(
                name="Bob Smith", role="Designer", skills=["CSS", "HTML", "UI/UX"]
            ),
            TeamMember(
                name="Carol Davis",
                role="Manager",
                skills=["Project Management", "Agile"],
            ),
        ]

    def get_project_stats(self) -> ProjectStats:
        """Get project statistics"""
        return ProjectStats(
            start_date="2025-03-17",
            version="1.0.0",
            features=[
                "Jinja Templates",
                "CSS Styling",
                "Flask Backend",
                "Responsive Design",
            ],
        )

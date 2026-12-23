from typing import List, Optional

from app.domain.entities import User
from app.domain.interfaces import UserRepository
from app.infra.db.repositories import SQLAlchemyUserRepository

user_repo: UserRepository = SQLAlchemyUserRepository()


def get_all_users() -> List[User]:
    """Получить всех пользователей"""
    return user_repo.get_all_users()


def get_user_by_id(user_id: int) -> Optional[User]:
    """Получить пользователя по ID"""
    return user_repo.get_user_by_id(user_id)


def create_user(username: str, email: str) -> User:
    """Создать нового пользователя"""
    return user_repo.create_user(username, email)


def update_user(
    user_id: int,
    username: Optional[str] = None,
    email: Optional[str] = None,
    is_admin: Optional[bool] = None,
) -> Optional[User]:
    """Обновить пользователя"""
    return user_repo.update_user(user_id, username, email, is_admin)


def delete_user(user_id: int) -> bool:
    """Удалить пользователя"""
    return user_repo.delete_user(user_id)

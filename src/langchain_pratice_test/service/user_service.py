from collections.abc import Sequence
from sqlite3 import IntegrityError
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.model import User
from langchain_pratice_test.repository.user_repository import UserRepository
from langchain_pratice_test.service.exceptions import (
    EmailAlreadyExistsError,
    UserNotFoundError,
)


class UserService:
    def __init__(self, session: AsyncSession, user_repository: UserRepository) -> None:
        self.user_repository = user_repository
        self.session = session

    async def create(self, name: str, email: str) -> User:
        if await self.user_repository.get_by_email(email):
            raise EmailAlreadyExistsError
        try:
            user = await self.user_repository.add(User(name=name, email=email))
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise EmailAlreadyExistsError from exc
        return user

    async def get_by_id(self, user_id: UUID) -> User:
        user = await self.user_repository.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError
        return user

    async def get_by_email(self, user_email: str) -> User:
        user = await self.user_repository.get_by_email(user_email.strip().lower())
        if user is None:
            raise UserNotFoundError
        return user

    async def list_all(self, limit: int, offset: int) -> Sequence[User]:
        return await self.user_repository.list_all(limit=limit, offset=offset)

    async def delete(self, user_id: UUID):
        user = await self.user_repository.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError
        await self.user_repository.delete(user)

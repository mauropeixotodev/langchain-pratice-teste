from collections.abc import Sequence
from sqlite3 import IntegrityError
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.model.conversations import Conversation
from langchain_pratice_test.repository.conversation_repository import (
    ConversationRepository,
)
from langchain_pratice_test.repository.user_repository import UserRepository
from langchain_pratice_test.service.exceptions import UserNotFoundError


class ConversationService:
    def __init__(
        self,
        session: AsyncSession,
        conversation_repository: ConversationRepository,
        user_repository: UserRepository,
    ):
        self.session = session
        self.conversation_repository = conversation_repository
        self.user_repository = user_repository

    async def create(self, title, user_id: UUID) -> Conversation:
        user = await self.user_repository.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError
        try:
            conversation = await self.conversation_repository.add(
                Conversation(title=title, user_id=user_id)
            )
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise UserNotFoundError from exc
        return conversation

    async def get_by_id(self, conversation_id: UUID) -> Conversation:
        conversation = await self.conversation_repository.get_by_id(conversation_id)
        if conversation is None:
            raise UserNotFoundError
        return conversation

    async def list_all(
        self, user_id: UUID, limit: int = 50, offset: int = 0
    ) -> Sequence[Conversation]:
        return await self.conversation_repository.list_all(
            user_id=user_id, limit=limit, offset=offset
        )

    async def delete(self, conversation_id: UUID):
        conversation = await self.conversation_repository.get_by_id(conversation_id)
        if conversation is None:
            raise UserNotFoundError
        await self.conversation_repository.delete(conversation)

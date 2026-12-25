from collections.abc import Sequence
from sqlite3 import IntegrityError
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.model import Message
from langchain_pratice_test.repository.conversation_repository import (
    ConversationRepository,
)
from langchain_pratice_test.repository.messages_repository import MessageRepository
from langchain_pratice_test.repository.user_repository import UserRepository
from langchain_pratice_test.service.exceptions import (
    ConversationNotFoundError,
    MessageNotFoundError,
    ParentMessageNotFoundError,
)


class MessageService:
    def __init__(
        self,
        session: AsyncSession,
        user_respository: UserRepository,
        conversation_repository: ConversationRepository,
        message_repository: MessageRepository,
    ) -> None:
        self.session = session
        self.user_repository = user_respository
        self.conversation_repository = conversation_repository
        self.message_repository = message_repository

    async def list_all(
        self, conversation_id: UUID, limit: int = 50, offset: int = 0
    ) -> Sequence[Message]:
        return await self.message_repository.list_all(
            conversation_id=conversation_id, limit=limit, offset=offset
        )

    async def create(
        self,
        conversation_id: UUID,
        parent_message_id: UUID,
        role: str,
        content: str,
    ) -> Message:
        parent_message = None
        conversation = await self.conversation_repository.get_by_id(conversation_id)
        if conversation is None:
            raise ConversationNotFoundError
        if parent_message_id != None:
            parent_message = await self.message_repository.get_by_id(parent_message_id)
            if parent_message != None:
                raise ParentMessageNotFoundError
        try:
            message = await self.message_repository.add(
                Message(
                    parent_message_id=parent_message_id,
                    conversation_id=conversation_id,
                    role=role,
                    content=content,
                )
            )
            await self.session.commit()
        except IntegrityError as exc:
            await self.session.rollback()
            raise IntegrityError from exc
        return message

    async def get_by_id(self, message_id) -> Message:
        message = await self.message_repository.get_by_id(message_id=message_id)
        if message is None:
            raise MessageNotFoundError
        return message

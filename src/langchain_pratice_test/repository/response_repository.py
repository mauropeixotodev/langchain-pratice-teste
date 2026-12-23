from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.model.responses import Response


class ResponseRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, response_id: UUID) -> Response | None:
        return await self.session.get(Response, response_id)

    async def list_all(
        self, conversation_id: UUID, limit: int = 50, offset: int = 0
    ) -> Sequence[Response]:
        stmt = (
            select(Response)
            .where(Response.conversation_id == conversation_id)
            .order_by(Response.created_at)
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.scalars(stmt)
        return result.all()

    async def add(self, response) -> Response:
        self.session.add(response)
        await self.session.flush()
        return response

    async def delete(self, response):
        await self.session.delete(response)
        await self.session.flush()

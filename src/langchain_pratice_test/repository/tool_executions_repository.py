from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.model.tool_executions import ToolExecution


class ToolExecutionReposiotry:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, tool_execution_id: UUID) -> ToolExecution | None:
        return await self.session.get(ToolExecution, tool_execution_id)

    async def list_all(
        self, response_id: UUID, limit: int = 50, offset: int = 0
    ) -> Sequence[ToolExecution]:
        stmt = (
            select(ToolExecution)
            .where(ToolExecution.response_id == response_id)
            .order_by(ToolExecution.created_at)
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.scalars(stmt)
        return result.all()

    async def add(self, tool_execution: ToolExecution) -> ToolExecution:
        self.session.add(tool_execution)
        await self.session.flush()
        return tool_execution

    async def delete(self, tool_execution: ToolExecution):
        await self.session.delete(tool_execution)
        await self.session.flush()

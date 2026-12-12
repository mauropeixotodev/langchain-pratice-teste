from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from langchain_pratice_test.config.database import get_db
from langchain_pratice_test.model.conversations import Conversation

router = APIRouter(prefix="/conversations", tags=["Conversations"])

DBSession = Annotated[AsyncSession, Depends(get_db)]


@router.get("")
async def get_conversations(db: DBSession):
    result = await db.scalars(select(Conversation))
    return result.all()

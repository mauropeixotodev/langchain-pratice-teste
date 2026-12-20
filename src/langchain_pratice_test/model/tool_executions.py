import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from langchain_pratice_test.config.database import Base


class ToolExecution(Base):
    __tablename__ = "tool_executions"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Relacionamento many_to_one
    response_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("responses.id"), index=True
    )

    tool_id: Mapped[uuid.UUID] = mapped_column()

    tool_call_id: Mapped[str] = mapped_column(String(255))

    arguments: Mapped[dict[str, Any]] = mapped_column(JSONB)

    output: Mapped[dict[str, Any] | None] = mapped_column(JSONB)

    status: Mapped[str] = mapped_column(String(255))

    latency_ms: Mapped[int | None] = mapped_column(Integer)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

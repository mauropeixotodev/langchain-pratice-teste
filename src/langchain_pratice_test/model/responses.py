import uuid
from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from langchain_pratice_test.config.database import Base


class Response(Base):
    __tablename__ = "responses"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Relacionamento many_to_one
    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("conversations.id"), index=True
    )

    # Relacionamento many_to_one (a mesma pergunta pode ter várias respostas)
    input_message_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("messages.id"))

    # Relacionamento many_to_one (o None permite que seja nulo)
    output_message_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("messages.id")
    )

    provider: Mapped[str] = mapped_column(String(255))

    model: Mapped[str] = mapped_column(String(255))

    status: Mapped[str] = mapped_column(String(255))

    input_tokens: Mapped[int | None] = mapped_column(Integer)

    output_tokens: Mapped[int | None] = mapped_column(Integer)

    latency_ms: Mapped[int | None] = mapped_column(Integer)

    cost: Mapped[Decimal | None] = mapped_column(Numeric(12, 6))

    error: Mapped[dict[str, Any] | None] = mapped_column(JSONB)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

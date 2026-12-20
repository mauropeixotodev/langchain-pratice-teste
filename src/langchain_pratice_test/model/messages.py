import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from langchain_pratice_test.config.database import Base


class Message(Base):
    __tablename__ = "messages"
    # definicao de chave primaria
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Relacionamento many_to_one: muitas mensagens pertencem a uma conversa.
    # - ForeignKey("conversations.id"): aponta para "tabela.coluna"; o banco só
    #   aceita o id de uma conversa que existe.
    # - index=True: cria um índice que acelera a busca das mensagens da conversa.
    # - Sem "| None": a coluna é NOT NULL, toda mensagem precisa de uma conversa.
    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("conversations.id"), index=True
    )

    # Relacionamento many_to_one com a própria tabela (autorreferência):
    # várias mensagens podem continuar a partir da mesma mensagem anterior.
    # - ForeignKey("messages.id"): aponta para o id de outra mensagem.
    # - "| None": a coluna aceita NULL, pois a primeira mensagem não tem anterior.
    parent_message_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("messages.id")
    )

    role: Mapped[str] = mapped_column(String(255))

    content: Mapped[dict[str, Any]] = mapped_column(JSONB)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

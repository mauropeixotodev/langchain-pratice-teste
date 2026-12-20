import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from langchain_pratice_test.config.database import Base


class Conversation(Base):
    __tablename__ = "conversations"
    # definicao de  chave primaria
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Relacionamento many_to_one: um usuário tem muitas conversas.
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), index=True)

    title: Mapped[str] = mapped_column(String(255))

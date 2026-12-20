import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from langchain_pratice_test.config.database import Base


class Conversation(Base):
    __tablename__ = "conversations"
    # definicao de  chave primaria
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    title: Mapped[str] = mapped_column(String(255))

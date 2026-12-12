from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = (
    "postgresql+asyncpg://chatbot_user:chatbot_password@localhost:5432/chatbot"
)

engine = create_async_engine(
    DATABASE_URL, pool_pre_ping=True, pool_size=10, max_overflow=20
)

SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with SessionLocal() as session:
        yield session

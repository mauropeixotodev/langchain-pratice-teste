from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# Endereço do banco: dialeto+driver://usuario:senha@servidor:porta/banco
# O asyncpg é o driver assíncrono do Postgres (permite usar await).
DATABASE_URL = (
    "postgresql+asyncpg://chatbot_user:chatbot_password@localhost:5432/chatbot"
)

# Engine: gerencia as conexões com o banco. Existe uma só para o app inteiro.
# - pool_pre_ping=True: testa a conexão antes de usar e troca se ela caiu.
# - pool_size=10: mantém até 10 conexões abertas para reaproveitar.
# - max_overflow=20: em picos, abre até 20 conexões extras (máximo de 30).
engine = create_async_engine(
    DATABASE_URL, pool_pre_ping=True, pool_size=10, max_overflow=20
)

# Fábrica de sessões: cada SessionLocal() cria uma sessão nova.
# - expire_on_commit=False: os objetos continuam legíveis depois do commit,
#   sem uma nova consulta (que daria erro MissingGreenlet no modo assíncrono).
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


# Classe mãe de todos os models. Quem herda dela é registrado no Base.metadata,
# a lista de tabelas que o Alembic usa para gerar as migrations.
class Base(DeclarativeBase):
    pass


# Dependência do FastAPI, usada com Depends(get_db): uma sessão por requisição.
# - yield: entrega a sessão para a rota e espera ela terminar.
# - async with: fecha a sessão no final, mesmo se der erro.
# O commit não é feito aqui: alterações sem commit são descartadas.
async def get_db():
    async with SessionLocal() as session:
        yield session

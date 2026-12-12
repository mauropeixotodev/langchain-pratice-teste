from contextlib import asynccontextmanager

from fastapi import FastAPI
from langchain_pratice_test.config.database import engine
from langchain_pratice_test.controller.conversations_controller import (
    router as conversation_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(title="Chatbot API", version="1.0.0", lifespan=lifespan)

app.include_router(conversation_router, prefix="/v1")


@app.get("/health")
async def health():
    return {"status": "UP"}

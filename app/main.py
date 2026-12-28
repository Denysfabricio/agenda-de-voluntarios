from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import criar_tabelas

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield

app = FastAPI(
    title="Agenda e Voluntários",
    description="Sistema de gerenciamento de eventos, agendas e escalas de participantes.",
    version="1.0.0",
    lifespan= lifespan
)


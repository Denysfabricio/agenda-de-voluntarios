from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.database import conectar_banco, criar_tabelas

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield

class Voluntario(BaseModel):
    nome: str = Field(min_length=2)
    telefone: str =Field(min_length=8)

app = FastAPI(
    title="Agenda e Voluntários",
    description="Sistema de gerenciamento de eventos, agendas e escalas de participantes.",
    version="1.0.0",
    lifespan= lifespan
)
@app.post("/voluntarios", status_code=201)
def cadrastrar_voluntario(voluntario: Voluntario):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
        INSERT INTO voluntarios (nome, telefone)
        VALUES (?, ?)""",
       (voluntario.nome, voluntario.telefone)
        )
        conexao.commit()

        novo_id = cursor.lastrowid
        return {
            "mensagem": "Voluntário cadrastrado com sucesso!",
            "id": novo_id,
            "telefone": voluntario.telefone
        }
    finally: 
        conexao.close()

@app.get("/voluntarios")
def listar_voluntarios():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        cursor.execute("SELECT * FROM voluntarios")
        voluntarios = cursor.fetchall()
        return [dict(voluntario) for voluntario in voluntarios]
    finally:
        conexao.close()

@app.put("/voluntarios/{voluntario_id}")
def atualizar_voluntario(voluntario_id: int, voluntario: Voluntario):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
        UPDATE voluntarios
        SET nome = ?, telefone = ?
        WHERE id = ?""",
        (voluntario.nome, voluntario.telefone, voluntario_id)
        )
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Voluntário não encontrado."
            )
        conexao.commit()
        return {
            "mensagem": "Voluntário atualizado com sucesso!",
            "id": voluntario_id,
            "nome": voluntario.nome,
            "telefone": voluntario.telefone
        }
    finally:
        conexao.close()

@app.delete("/voluntarios/{voluntario_id}")
def excluir_voluntario(voluntario_id: int):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
        UPDATE voluntarios
        SET ativo = 0
        WHERE id = ? AND ativo = 1 """,
        (voluntario_id,)
        )
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Voluntário não encontrado ou já desativado."
            )
        conexao.commit()
        return{
            "mensagem": "Voluntário desativado com sucesso!",
            "id": voluntario_id
        }
    finally:
        conexao.close()

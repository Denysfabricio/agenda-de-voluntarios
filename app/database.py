import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE = BASE_DIR / "agenda.db"

def conectar_banco():
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory =sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao

def criar_tabelas():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS voluntarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        nome TEXT NOT NULL,
        telefone TEXT NOT NULL,
        ativo INTEGER DEFAULT 1 )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS eventos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        descricao TEXT,
        data_hora TEXT NOT NULL )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS escalas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        evento_id INTEGER NOT NULL,
        voluntario_id INTEGER NOT NULL,
        funcao TEXT NOT NULL,
        status_confirmacao TEXT DEFAULT 'Pendente',
        FOREIGN KEY (evento_id)
            REFERENCES eventos (id),
        FOREIGN KEY (voluntario_id)
            REFERENCES voluntarios (id),
        UNIQUE (evento_id, voluntario_id)
    )""")
    conexao.commit()
    conexao.close()
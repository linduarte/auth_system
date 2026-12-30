"""Módulo responsável pela conexão e inicialização do banco de dados."""

import sqlite3

DB_NAME = "users.db"


def get_connection():
    """Cria e retorna uma conexão configurada com o banco de dados."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Permite acessar colunas pelo nome
    return conn


def init_db():
    """Cria as tabelas necessárias no banco de dados."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            failed_attempts INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

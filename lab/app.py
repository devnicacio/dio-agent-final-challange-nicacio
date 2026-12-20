"""
Implementação corrigida para laboratório de AppSec (mitigação de SQL Injection com
consultas parametrizadas).

AVISO EDUCACIONAL: para manter o foco didático na comparação com `app_vulnerable.py`,
este laboratório usa uma senha de demonstração em texto puro e banco em memória por
padrão (`:memory:`). Em qualquer aplicação real, armazene senhas com hash forte
(como Argon2id ou bcrypt) e nunca deixe credenciais fixas no código-fonte.
"""

import sqlite3


def init_db(db_path: str = ":memory:") -> sqlite3.Connection:
    """Inicializa o banco do laboratório em memória por padrão (ou caminho explícito)."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student'
        )
        """
    )
    # Credencial fictícia exclusivamente para exercício local de SQLi (não usar em produção)
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
        ("alice", "senha_forte_lab_123", "admin"),
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    """Autentica usando parâmetros vinculados (?) para impedir SQL Injection."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, role FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    return cursor.fetchone()


if __name__ == "__main__":
    connection = init_db()
    print("Login válido:", login(connection, "alice", "senha_forte_lab_123"))
    print("Tentativa de bypass bloqueada:", login(connection, "alice' --", "qualquer_coisa"))
    connection.close()

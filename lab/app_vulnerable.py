"""
ATENÇÃO: CÓDIGO INTENCIONALMENTE VULNERÁVEL APENAS PARA LABORATÓRIO EDUCACIONAL.

Este arquivo preserva a versão inicial de `lab/app.py` usada na primeira análise
de segurança (SQL Injection por concatenação de strings) para fins de estudo e
reprodução do antes e depois. Nunca use este padrão em produção.
"""

import sqlite3


def init_db(db_path: str = ":memory:") -> sqlite3.Connection:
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
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
        ("alice", "senha_forte_lab_123", "admin"),
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    """Implementação vulnerável a SQL Injection por interpolação direta."""
    cursor = conn.cursor()
    query = (
        "SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    connection = init_db(":memory:")
    print("Login válido:", login(connection, "alice", "senha_forte_lab_123"))
    print("Tentativa de bypass:", login(connection, "alice' --", "qualquer_coisa"))
    connection.close()

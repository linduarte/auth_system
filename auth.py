"""Módulo de autenticação de usuários."""

import secrets
import sqlite3

from werkzeug.security import check_password_hash, generate_password_hash

from database import get_connection  # pylint: disable=no-name-in-module

MAX_ATTEMPTS = 5
# Armazena sessões ativas em memória: {token: email}
active_sessions = {}


def register_user(email: str, password: str) -> tuple[bool, str]:
    """Create a new user account and return success status and message."""
    email = email.strip().lower()
    if not email or len(password) < 6:
        return False, "E-mail inválido ou senha com menos de 6 caracteres."

    password_hash = generate_password_hash(password)

    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO users (email, password_hash) VALUES (?, ?)",
            (email, password_hash),
        )
        conn.commit()
        return True, "Conta criada com sucesso!"
    except sqlite3.IntegrityError:
        return False, "Este e-mail já está cadastrado."
    finally:
        conn.close()


def login_user(email: str, password: str) -> tuple[str | None, str]:
    """Authenticate a user and return a session token or an error message."""
    email = email.strip().lower()
    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()

    if not user:
        conn.close()
        return None, "E-mail ou senha inválidos."

    if user["failed_attempts"] >= MAX_ATTEMPTS:
        conn.close()
        return None, "Conta bloqueada por excesso de tentativas."

    if check_password_hash(user["password_hash"], password):
        # Zera o contador de falhas ao acertar
        conn.execute("UPDATE users SET failed_attempts = 0 WHERE id = ?", (user["id"],))
        conn.commit()
        conn.close()

        # Gera um token aleatório seguro para manter a sessão
        token = secrets.token_hex(16)
        active_sessions[token] = email
        return token, f"Bem-vindo(a), {email}!"
    else:
        conn.execute(
            "UPDATE users SET failed_attempts = failed_attempts + 1 WHERE id = ?",
            (user["id"],),
        )
        conn.commit()
        tentativas_restantes = MAX_ATTEMPTS - (user["failed_attempts"] + 1)
        conn.close()
        return (
            None,
            f"Senha incorreta. Tentativas restantes: {max(0, tentativas_restantes)}",
        )


def get_current_user(token: str | None) -> str | None:
    """Return the email associated with an active session token."""
    if not token:
        return None
    return active_sessions.get(token)


def logout_user(token: str | None) -> None:
    """Remove an active session associated with the given token."""
    if token and token in active_sessions:
        del active_sessions[token]

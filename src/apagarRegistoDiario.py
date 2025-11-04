from __future__ import annotations
from typing import List, Optional
import database


def get_registo_by_id(registo_id: int):
    """Devolve um único registo (registo_diario) pelo seu id ou nenhum se não for encontrado."""
    conn = database.get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM registos_diarios WHERE registo_id = ?", (registo_id,))
    row = cur.fetchone()
    conn.close()
    return row


def list_registos_by_user(user_id: int) -> List:
    """Devolve todos os registos de um certo user_id como uma lista de sqlite3.Row."""
    conn = database.get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM registos_diarios WHERE user_id = ? ORDER BY data_registo", (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def delete_registo_by_id(registo_id: int, user_id: Optional[int] = None) -> bool:
    """
    Apagar um registo (registo_diario) por id.

    If user_id is provided, verifies ownership before deleting and raises
    PermissionError if the record doesn't belong to that user.

    Returns True if a row was deleted, False if no such id existed.
    """
    conn = database.get_db_connection()
    cur = conn.cursor()

    if user_id is not None:
        cur.execute("SELECT user_id FROM registos_diarios WHERE registo_id = ?", (registo_id,))
        row = cur.fetchone()
        if row is None:
            conn.close()
            return False
        if row['user_id'] != user_id:
            conn.close()
            raise PermissionError("Registo não pertence ao utilizador fornecido")

    cur.execute("DELETE FROM registos_diarios WHERE registo_id = ?", (registo_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    return deleted > 0

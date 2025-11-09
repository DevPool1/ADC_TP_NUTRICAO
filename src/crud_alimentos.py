import sqlite3
from database import get_db_connection

def create_alimento(nome, calorias, proteinas, hidratos, gorduras):
    """
    Adiciona um novo alimento à base de dados.
    Verifica se o nome já existe.
    """
    sql = """INSERT INTO alimentos (nome, calorias, proteinas, hidratos, gorduras)
             VALUES (?, ?, ?, ?, ?)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome, calorias, proteinas, hidratos, gorduras))
            conn.commit()
            print(f"Alimento '{nome}' criado com sucesso!")
            return cursor.lastrowid
    except sqlite3.IntegrityError:
        print(f"Erro: O alimento '{nome}' já existe na base de dados.")
        return None
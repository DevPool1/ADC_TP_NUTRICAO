import sqlite3
from database import get_db_connection

def create_alimento(nome, calorias, proteinas, hidratos, gorduras):
    """
    Adiciona um novo alimento à base de dados.
    Verifica se o nome já existe.
    """
    if not nome or not nome.strip():
        print("Erro: O nome do alimento não pode estar vazio.")
        return None
    
    if calorias < 0 or proteinas < 0 or hidratos < 0 or gorduras < 0:
        print("Erro: Valores nutricionais não podem ser negativos.")
        return None
    
    sql = """INSERT INTO alimentos (nome, calorias, proteinas, hidratos, gorduras)
             VALUES (?, ?, ?, ?, ?)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome.strip(), calorias, proteinas, hidratos, gorduras))
            conn.commit()
            print(f"Alimento '{nome}' criado com sucesso!")
            return cursor.lastrowid
    except sqlite3.IntegrityError:
        print(f"Erro: O alimento '{nome}' já existe na base de dados.")
        return None
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return None
    
def get_all_alimentos():
    """Retorna todos os alimentos da base de dados, ordenados por nome."""
    sql = "SELECT * FROM alimentos ORDER BY nome"
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql)
        return cursor.fetchall() 

def get_alimento_by_nome(nome):
    """Pesquisa alimentos cujo nome contenha o texto_pesquisa."""
    sql = "SELECT * FROM alimentos WHERE nome LIKE ? ORDER BY nome"
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (f'%{nome}%',)) 
        return cursor.fetchall()
    
def update_alimento(alimento_id, nome, calorias, proteinas, hidratos, gorduras):
    """Atualiza um alimento existente pelo seu ID."""
    if not nome or not nome.strip():
        print("Erro: O nome do alimento não pode estar vazio.")
        return False
    
    if calorias < 0 or proteinas < 0 or hidratos < 0 or gorduras < 0:
        print("Erro: Valores nutricionais não podem ser negativos.")
        return False
        
    sql = """UPDATE alimentos 
             SET nome = ?, calorias = ?, proteinas = ?, hidratos = ?, gorduras = ?
             WHERE alimento_id = ?"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome.strip(), calorias, proteinas, hidratos, gorduras, alimento_id))
            conn.commit()
            if cursor.rowcount > 0:
                print(f"Alimento '{nome}' atualizado com sucesso!")
                return True
            else:
                print("Erro: Alimento não encontrado.")
                return False
    except sqlite3.IntegrityError:
        print(f"Erro: Já existe um alimento com o nome '{nome}'.")
        return False
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return False
    
def delete_alimento(alimento_id):
    """Apaga um alimento pelo seu ID."""
    sql = "DELETE FROM alimentos WHERE alimento_id = ?"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (alimento_id,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return False
import sqlite3
from database import get_db_connection
import datetime 

def create_registo(user_id, alimento_id, quantidade_gramas, tipo_refeicao):
    """
    Adiciona um novo registo de refeição à base de dados para um utilizador.
    """
    data_registo = datetime.datetime.now().isoformat()
    
    sql = """INSERT INTO registos_diarios (user_id, alimento_id, data_registo, quantidade_gramas, tipo_refeicao)
             VALUES (?, ?, ?, ?, ?)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (user_id, alimento_id, data_registo, quantidade_gramas, tipo_refeicao))
            conn.commit()
            print(f"Registo criado com sucesso!")
            return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Erro ao criar registo: {e}")
        return None

def get_registos_by_user(user_id, data_str=None):
    """
    Retorna todos os registos de um utilizador.
    Se a data for fornecida (formato 'YYYY-MM-DD'), filtra por esse dia.
    Usa JOIN para mostrar o nome do alimento, o que é muito melhor para o utilizador.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Esta query é mais avançada (usa JOIN) e mais robusta
    sql = """
    SELECT 
        r.registo_id,
        r.data_registo,
        r.tipo_refeicao,
        r.quantidade_gramas,
        a.nome AS alimento_nome,
        (a.calorias * r.quantidade_gramas / 100.0) AS calorias_total,
        (a.proteinas * r.quantidade_gramas / 100.0) AS proteinas_total,
        (a.hidratos * r.quantidade_gramas / 100.0) AS hidratos_total,
        (a.gorduras * r.quantidade_gramas / 100.0) AS gorduras_total
    FROM registos_diarios AS r
    JOIN alimentos AS a ON r.alimento_id = a.alimento_id
    WHERE r.user_id = ?
    """
    
    params = (user_id,)
    
    if data_str:
        # Adiciona o filtro de data à query
        sql += " AND date(r.data_registo) = ?"
        params += (data_str,)
        
    sql += " ORDER BY r.data_registo DESC"
    
    cursor.execute(sql, params)
    registos = cursor.fetchall()
    conn.close()
    return registos

def update_registo(registo_id, user_id, nova_quantidade, novo_tipo):
    """
    Atualiza a quantidade ou tipo de um registo.
    Verifica se o registo pertence ao utilizador.
    """
    sql = """UPDATE registos_diarios 
             SET quantidade_gramas = ?, tipo_refeicao = ?
             WHERE registo_id = ? AND user_id = ?"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nova_quantidade, novo_tipo, registo_id, user_id))
            conn.commit()
            if cursor.rowcount == 0:
                print("Erro: Registo não encontrado ou não pertence a este utilizador.")
                return False
            print("Registo atualizado com sucesso!")
            return True
    except sqlite3.Error as e:
        print(f"Erro ao atualizar registo: {e}")
        return False

def delete_registo(registo_id, user_id):
    """
    Apaga um registo.
    Verifica se o registo pertence ao utilizador.
    """
    sql = "DELETE FROM registos_diarios WHERE registo_id = ? AND user_id = ?"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (registo_id, user_id))
            conn.commit()
            if cursor.rowcount == 0:
                print("Erro: Registo não encontrado ou não pertence a este utilizador.")
                return False
            print("Registo apagado com sucesso!")
            return True
    except sqlite3.Error as e:
        print(f"Erro ao apagar registo: {e}")
        return False
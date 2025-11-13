
import user
import database
class Admin(user):
    def __init__ (self, username , password_plain , peso_kg = None, altura_cm = None, objetivo_calorias = None):
        super().__init__(username , password_plain , peso_kg = None, altura_cm = None, objetivo_calorias = None)
        
    def pesquisar_user():
        sql = """SELECT 
                user_id, 
                username, 
                peso_kg, 
                altura_cm, 
                objetivo_calorias 
             FROM users 
             WHERE username = ?"""

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,))
        user_record = cursor.fetchone()
        
    def listar_users():
     with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,))
        user_record = cursor.fetchone()
    cursor.execute("""
        SELECT username,(SELECT COUNT(*) FROM users) AS total_utilizadores
        FROM users
        ORDER BY username;
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n=== Lista de Utilizadores ===")
    for username, total in rows:
        print(f"Username: {username}")
    print(f"\nTotal de utilizadores registados: {rows[0][1] if rows else 0}")


def estatisticas_gerais():
    """Mostra médias de peso, altura e objetivo calórico."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            COUNT(*) AS total_utilizadores,
            ROUND(AVG(peso_kg), 2) AS peso_medio,
            ROUND(AVG(altura_cm), 1) AS altura_media,
            ROUND(AVG(objetivo_calorias), 0) AS objetivo_medio
        FROM users;
    """)
    result = cursor.fetchone()
    conn.close()

    total, peso_medio, altura_media, objetivo_medio = result

    print("\n=== Estatísticas Gerais ===")
    print(f"Total de utilizadores : {total}")
    print(f"Peso médio            : {peso_medio or 'N/D'} kg")
    print(f"Altura média          : {altura_media or 'N/D'} cm")
    print(f"Objetivo calórico méd.: {objetivo_medio or 'N/D'} kcal")


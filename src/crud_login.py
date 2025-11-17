import sqlite3
import os
import getpass
from database import get_db_connection
from utils import hash_password, check_password

def create_user(username, password_plain, peso_kg=None, altura_cm=None, objetivo_calorias=None, role="user"):    
    """
    Este método cria um novo utilizador e guarda a informação na base de dados.

    :param username: Nome do utilizador 
    :type username: str
    :param password_plain: Uma palavra-passe simples
    :type password_plain: str
    :param peso_kg: Peso do utilizador em kg
    :type peso_kg: float
    :param altura_cm: Altura do utilizador em centímetros
    :type altura_cm: int
    :param objetivo_calorias: Objetivo diário de calorias do utilizador
    :type objetivo_calorias: int
    :return: O ID do novo utilizador ou None se o nome de utilizador já existir
    :rtype: int or None
    
    """
    password_encriptada = hash_password(password_plain)
    
    sql = """INSERT INTO users(username, password_hash, peso_kg, altura_cm, objetivo_calorias, role) 
            VALUES (?, ?, ?, ?, ?, ?)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (username, password_encriptada, peso_kg, altura_cm, objetivo_calorias, role))
            conn.commit()
            return cursor.lastrowid
        
    except sqlite3.IntegrityError:
        print(f"Erro: O nome de utilizador '{username}' já existe.")
        return None
    
def create_admin_user(username, password_plain, peso_kg=None, altura_cm=None, objetivo_calorias=None):
    """
    Cria um utilizador com role de administrador.

    :param username: Nome do utilizador
    :type username: str
    :param password_plain: Palavra-passe em texto simples
    :type password_plain: str
    :param peso_kg: Peso do utilizador em kg
    :type peso_kg: int
    :param altura_cm: Altura do utilizador em centímetros
    :type altura_cm: int
    :param objetivo_calorias: Objetivo diário de calorias do utilizador
    :type objetivo_calorias: int
    :return: O ID do novo utilizador administrador ou None se o nome de utilizador já existir
    :rtype: int or None
    """
    return create_user(username, password_plain, peso_kg, altura_cm, objetivo_calorias, "admin")
    
def get_UserById(user_id):
    """
    Este método faz a pesquisa de um utilizador pelo seu ID.
    
    :param user_id: ID do utilizador
    :type user_id: int
    :return: Registo do utilizador ou None se não for encontrado
    :rtype: tuple or None

    """
    sql = """SELECT * FROM users WHERE user_id = ?"""
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (user_id,))
        return cursor.fetchone()
    
def update_user(user_id, username, peso_kg, altura_cm, objetivo_calorias):
    """
    Este método atualiza os dados de um utilizador que já existe pelo seu ID.

    :param user_id: ID do utilizador
    :type user_id: int
    :param username: Novo nome do utilizador
    :type username: str
    :param peso_kg: Novo peso do utilizador em kg
    :type peso_kg: int
    :param altura_cm: Nova altura do utilizador em centímetros
    :type altura_cm: int
    :param objetivo_calorias: Novo objetivo diário de calorias do utilizador
    :type objetivo_calorias: int
    :return: True se a atualização foi bem sucedida, False caso contrário
    :rtype: bool

    """
    sql = """UPDATE users SET username = ?, peso_kg = ?, altura_cm = ?, objetivo_calorias = ? WHERE user_id = ?"""
            
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username, peso_kg, altura_cm, objetivo_calorias, user_id))
        conn.commit()
        return cursor.rowcount
    
def recover_password(username):
    """
    Este método permite recuperar a palavra-passe de um utilizador, com verificação através email de recuperação ficticio username@gmail.com.

    :param username: Nome do utilizador
    :type username: str
    :return: None
    :rtype: None
    """
    email = input(f"Introduza o email de recuperação ({username}@gmail.com): ")
    if email == f"{username}@gmail.com":
        new_pass = getpass.getpass("Escreva a nova password: ")
        
        if len(new_pass) < 3:
            print("Erro: Password deve ter pelo menos 3 caracteres.")
            return

        new_hash = hash_password(new_pass)
        
        sql = """UPDATE users
                SET password_hash = ?
                WHERE username = ?"""

        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (new_hash, username))
            conn.commit()
            
        if cursor.rowcount > 0:
            print("Password atualizada com sucesso.")
        else:
            print("Utilizador não encontrado. Nenhuma password foi atualizada.")
    else:
        print("O email não coincide.")

    
def login(username, password_plain):
    """
    Este método permite o login de um utilizador, verificando a palavra-passe.
    
    :param username: Nome do utilizador
    :type username: str
    :param password_plain: Palavra-passe em texto simples
    :type password_plain: str
    :return: Registo do utilizador se o login for bem sucedido, None caso contrário
    :rtype: tuple or None

    """
    sql = """SELECT * FROM users WHERE username = ? """
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,))
        user_record = cursor.fetchone()

        if not user_record:
            print("Utilizador nao encontrado")
            return None

        count = 0
        while count < 3:
            if check_password(user_record['password_hash'], password_plain):
                print("Login bem sucedido")
                return user_record
            else:
                count += 1
                if count < 3:
                    print ("Password errada... Tente Novamente")
                    password_plain = getpass.getpass("Introduza novamente a password: ")
        
        print("Password errada 3 vezes.")
        recover = input("Deseja repor a palavra passe? (S/N) ")
        if recover.lower() == "s":
            recover_password(user_record["username"]) 
        return None
        
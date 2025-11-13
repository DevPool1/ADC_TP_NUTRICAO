import sqlite3
import os
import getpass

from database import get_db_connection
from utils import hash_password, check_password


def create_user(username, password_plain, peso_kg = None, altura_cm = None, objetivo_calorias=None):
    password_encriptada = hash_password(password_plain)
    
    sql = """INSERT INTO users(username, password_hash, peso_kg, altura_cm, objetivo_calorias) 
            VALUES (?, ?, ?, ?, ?)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (username, password_encriptada, peso_kg, altura_cm, objetivo_calorias))
            conn.commit()
            return cursor.lastrowid
        
    except sqlite3.IntegrityError:
        print(f"Erro: O nome de utilizador '{username}' já existe.")
        return None
    
def get_UserById(user_id):
    sql = "SELECT * FROM users WHERE user_id = ?"
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (user_id,))
        return cursor.fetchone()
    
def update_user(user_id, username, peso_kg, altura_cm, objetivo_calorias):
    sql = """UPDATE users
            SET username = ?, peso_kg = ?, altura_cm = ?, objetivo_calorias = ?
            WHERE user_id = ?"""
            
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username, peso_kg, altura_cm, objetivo_calorias, user_id))
        conn.commit()
        return cursor.rowcount
    
def recover_password(username):
    email = input("Introduza o email de recuperação(username@gmail.com): ")
    if email == f"{username}@gmail.com":
        new_pass = getpass.getpass("Escreva a nova password: ")
        new_hash = hash_password(new_pass)
        
        sql = """UPDATE users SET password_hash = ? WHERE username = ?"""

        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (new_hash, username))
            conn.commit()
            
        if cursor.rowcount > 0:
            print("Password atualizada com sucesso.")
        else:
            print("Utilizador não encontrado. Nenhuma password foi atualizada.")
    else:
        print("O email não coincide, tente username@gmail.com")

    
def login(username, password_plain):
    sql = """SELECT * FROM USERS WHERE username = ? """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,)) #devolve tupla consoante o username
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
                    print ("Password errada...\nTente Novamente")
                    password_plain = getpass.getpass("Introduza novamente a password: ")
        
        print("Password errada 3 vezes.")
        recover = input("Deseja repor a palavra passe? S/N ")
        if recover.lower() == "s":
            recover_password(user_record["username"]) 
        return None 
        
import sqlite3
import os

from database import get_db_connection
from utils import hash_password, check_password


def create_user(username, password, peso_kg = None, altura_cm = None, objetivo_calorias=None):
    password_encriptada = hash_password(password)
    
    sql = """INSERT INTO  users(username, password_encriptada, peso_kg, altura_cm, objetivo_calorias) 
            VALUES (username, password_encriptada, peso_kg, altura_cm, objetivo_calorias)"""
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (username, password_encriptada, peso_kg, altura_cm, objetivo_calorias))
            conn.commit()
            return cursor.lastrowid
        
    except sqlite3.IntegrityError:
        print(f"Erro: O nome de utilizador '{username}' já existe.")
        return None

def login(username, password):
    sql = """SELECT * FROM USERS WHERE username = ? """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,))
        nome = cursor.fetchone()
        print(nome)
        
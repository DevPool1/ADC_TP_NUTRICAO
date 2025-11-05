import sqlite3
import os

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
    """ Encontra um utilizador pelo seu user_id. """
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
        cursor.execute(sql, (peso_kg, altura_cm, objetivo_calorias, user_id))
        conn.commit()
        return cursor.rowcount 
    
def login(username, password_plain):
    sql = """SELECT * FROM USERS WHERE username = ? """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (username,))
        username = cursor.fetchone()
        
        if username:
            if check_password(username['password_hash'], password_plain):
                return username
        return None
        
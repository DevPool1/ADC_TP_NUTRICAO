
import user
import database
import sqlite3
import os
from user import User
from database import get_db_connection
class Admin(User):
    def __init__ (self, username , password_plain , peso_kg = None, altura_cm = None, objetivo_calorias = None):
        super().__init__(username, password_plain, peso_kg, altura_cm, objetivo_calorias)
        
    def pesquisar_user(username):
        sql = """SELECT  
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
            
        if not user_record:
            print("Utilizador não encontrado.")
            return None

        nome, peso, altura, objetivo = user_record

        print("\n=== Dados do Utilizador ===")
        print(f"Username           : {nome}")
        print(f"Peso (kg)          : {peso if peso is not None else 'N/D'}")
        print(f"Altura (cm)        : {altura if altura is not None else 'N/D'}")
        print(f"Objetivo Calorias  : {objetivo if objetivo is not None else 'N/D'}")

        return {
            "username": nome,
            "peso_kg": peso,
            "altura_cm": altura,
            "objetivo_calorias": objetivo
        }
        
    def nr_utilizadores():
        sql = """
            SELECT 
            username, (SELECT COUNT(*) FROM users) 
            AS total_utilizadores
            FROM users
            ORDER BY username;
            """

        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            qtd = cursor.fetchall()
            
        print("\n=== Quantidade de Utilizadores ===")
        print(f"\nTotal de utilizadores registados: {len(qtd)}\n")
    
    def listar_utilizadores():
        sql = """SELECT username FROM users ORDER BY username;"""

        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            pess = cursor.fetchall()
            
        print("\n=== Lista de Utilizadores ===")
        for (username,) in pess:
            print(f"Username: {username}")

    def inserir_em_lote (nome, calorias, proteinas, hidratos, gorduras):
        
    #criar delete de user
    #carregar dados em lote(varios ao memso tempo por exemplo em refeiçeos)
    #criar estatisticas
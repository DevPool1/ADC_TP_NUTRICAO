import user
import sqlite3
import os
import utils
import getpass
from user import User
from database import get_db_connection

class Admin(User):
    def __init__(self, username, password_plain=None, peso_kg=None, altura_cm=None, objetivo_calorias=None):
        super().__init__(username, peso_kg, altura_cm, objetivo_calorias)
        self.role = "admin"
       
    @staticmethod
    def pesquisar_user(username):
        sql = """SELECT username, peso_kg, altura_cm, objetivo_calorias, role
                FROM users
                WHERE username = ?"""
       
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (username,))
            user_record = cursor.fetchone()
           
        if not user_record:
            print("Utilizador não encontrado.")
            return None
 
        nome, peso, altura, objetivo, role = user_record
 
        print("\n=== Dados do Utilizador ===")
        print(f"Username           : {nome}")
        print(f"Role               : {role}")
        print(f"Peso (kg)          : {peso if peso is not None else 'N/D'}")
        print(f"Altura (cm)        : {altura if altura is not None else 'N/D'}")
        print(f"Objetivo Calorias  : {objetivo if objetivo is not None else 'N/D'}")
 
        return {
            "username": nome,
            "peso_kg": peso,
            "altura_cm": altura,
            "objetivo_calorias": objetivo,
            "role": role
        }     
       
    @staticmethod
    def nr_utilizadores():
        sql = """SELECT COUNT(*) AS total_utilizadores FROM users"""
 
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            qtd = cursor.fetchone()
           
        print("\n=== Quantidade de Utilizadores ===")
        if qtd:
            print(f"\nTotal de utilizadores registados: {qtd['total_utilizadores']}\n")
   
    @staticmethod
    def listar_utilizadores():
        sql = """SELECT username, role FROM users ORDER BY username;"""
 
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            pess = cursor.fetchall()
           
        print("\n=== Lista de Utilizadores ===")
        for user in pess:
            print(f"Username: {user['username']} (Role: {user['role']})")
 
    @staticmethod
    def inserir_em_lote():
        print("Insira os alimentos em lote no formato:\n")
        print("nome,calorias,proteinas,hidratos,gorduras,nome,calorias,...\n")
        lote = input("Insira os dados>>>")
        dados = [x.strip() for x in lote.split(",")]
        if len(dados) % 5 != 0:
            print("Erro: o formato dos dados deve ser (nome, calorias, proteinas, hidratos, gorduras).")
            return
   
        lote_dados = []
        for i in range (0,len(dados), 5):
            nome = dados[i]
            try:
                calorias = int(dados[i+1])
                proteinas = float(dados[i+2])
                hidratos = float(dados[i+3])
                gorduras = float(dados[i+4])
            except ValueError:
                print(f"Erro: valores numéricos inválidos no alimento '{nome}'.")
                return
            lote_dados.append((nome, calorias, proteinas, hidratos, gorduras))
 
        sql_insert = """INSERT OR IGNORE INTO alimentos
                        (nome, calorias, proteinas, hidratos, gorduras)
                        VALUES (?, ?, ?, ?, ?);"""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(sql_insert, lote_dados)
            conn.commit()
 
    def apagar_em_lote():
        print("Introduza os IDs dos alimentos a eliminar, separados por vírgulas.")
        print("Exemplo: 1,5,7,10")
        entrada = input(">> ")
        ids_str = [x.strip() for x in entrada.split(",") if x.strip()]
       
        if not ids_str:
            print("Nenhum ID fornecido.")
            return
 
        ids = []
        for item in ids_str:
 
            if not item.isdigit():
                print(f"Erro: '{item}' não é um ID válido.")
                return
           
            ids.append((int(item),))  # cada ID numa tupla para executemany
 
        sql_delete = """DELETE FROM alimentos
                        WHERE alimento_id = ?;"""
 
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(sql_delete, ids)
            conn.commit()
 
        print(f"{len(ids)} tentativas de eliminação efetuadas (IDs inexistentes foram ignorados).")
 
    def apagar_user():
        id_ou_user = input("Deseja apagar por (id ou username): ").strip().lower()
       
        if id_ou_user == "id":
           
            user_id = int(input("Insira o id do user que deseja apagar: "))
 
            sql ="""DELETE FROM users
                    WHERE user_id = ?;"""
           
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(sql, (user_id,))
                conn.commit()
 
            print(f"Utilizador com user_id({user_id}) apagado com sucesso")
 
           
        elif id_ou_user == "username":
            user_name = input("Insira o username do user que deseja apagar: ").strip()
 
            sql ="""DELETE FROM users
                    WHERE username = ?;"""
 
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(sql, (user_name,))
                conn.commit()
 
            print(f"Utilizador {user_name} apagado com sucesso")
 
        else:
            print("Opção invalida")
            return
        
    def criar_admin():
        
        username = input("Qual o username?: ")
        passa_n = getpass.getpass("Insira a sua palavra pass:")
        passa = utils.hash_password(passa_n)
        sql_admin = """ INSERT OR IGNORE INTO users (username, password_hash, peso_kg, altura_cm, objetivo_calorias, role)
            VALUES (?, ?, ?, ?, ?, ?);"""

        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql_admin, (username, passa, 60, 170, 1000, "admin"))
            conn.commit()


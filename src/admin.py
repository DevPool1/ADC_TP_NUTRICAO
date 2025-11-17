import user
import sqlite3
import os
import utils
import getpass
import crud_login
from user import User
from database import get_db_connection

class Admin(User):
    def __init__(self, username, password_plain=None, peso_kg=None, altura_cm=None, objetivo_calorias=None):
        """Inicializa um objeto Admin, que é uma subclasse de User com privilégios administrativos.
         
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
         :return: None
         :rtype: None
         
         """
        super().__init__(username, peso_kg, altura_cm, objetivo_calorias)
        self.role = "admin"
       
    @staticmethod
    def pesquisar_user(username):
        """Pesquisa e exibe informações de um utilizador pelo seu nome de utilizador.
        
        :param username: Nome do utilizador a ser pesquisado.
        :type username: str
        :return: Dicionário com os dados do utilizador ou None se não encontrado.
        :rtype: dict or None
        
        """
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
        """
        Conta e exibe o número total de utilizadores registados na base de dados.
        
        :return: None
        :rtype: None
         
        """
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
        """
        Lista todos os utilizadores registados na base de dados.
        
        :return: None
        :rtype: None
         
        """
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
        """
        Insere múltiplos alimentos na base de dados a partir de uma entrada em lote.
        
        :return: None
        :rtype: None
         
        """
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
                
                if not nome or calorias < 0 or proteinas < 0 or hidratos < 0 or gorduras < 0:
                     print(f"Erro: Dados inválidos para o alimento '{nome}'. Saltando.")
                     continue
                
                lote_dados.append((nome, calorias, proteinas, hidratos, gorduras))
            except ValueError:
                print(f"Erro: valores numéricos inválidos no alimento '{nome}'. Saltando.")
                continue
 
        sql_insert = """INSERT OR IGNORE INTO alimentos
                        (nome, calorias, proteinas, hidratos, gorduras)
                        VALUES (?, ?, ?, ?, ?);"""
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.executemany(sql_insert, lote_dados)
                conn.commit()
                print(f"Inseridos/Ignorados {len(lote_dados)} alimentos.")
        except sqlite3.Error as e:
            print(f"Erro de base de dados ao inserir em lote: {e}")
 
    @staticmethod
    def apagar_em_lote():
        """
        Apaga múltiplos alimentos da base de dados com base nos IDs fornecidos em lote.
        
        :return: None
        :rtype: None
         
        """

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
                print(f"Erro: '{item}' não é um ID válido. Saltando.")
                continue
            ids.append((int(item),))
 
        sql_delete = """DELETE FROM alimentos WHERE alimento_id = ?;"""
 
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.executemany(sql_delete, ids)
                conn.commit()
            print(f"Tentativa de eliminação de {len(ids)} IDs concluída.")
        except sqlite3.Error as e:
            print(f"Erro de base de dados ao apagar em lote: {e}")
 
    @staticmethod
    def apagar_user():
        """
        Apaga um utilizador da base de dados com base no ID ou nome de utilizador fornecido.
        
        :return: None
        :rtype: None
         
        """
        id_ou_user = input("Deseja apagar por (id ou username): ").strip().lower()
       
        try:
            if id_ou_user == "id":
                user_id = int(input("Insira o id do user que deseja apagar: "))
                sql ="""DELETE FROM users WHERE user_id = ?;"""
                param = (user_id,)
                msg = f"Utilizador com user_id({user_id}) apagado com sucesso"
            
            elif id_ou_user == "username":
                user_name = input("Insira o username do user que deseja apagar: ").strip()
                sql ="""DELETE FROM users WHERE username = ?;"""
                param = (user_name,)
                msg = f"Utilizador {user_name} apagado com sucesso"
                
                if user_name == 'admin1': 
                    print("Erro: Não é permitido apagar o admin principal.")
                    return

            else:
                print("Opção invalida")
                return

            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(sql, param)
                conn.commit()
                if cursor.rowcount > 0:
                    print(msg)
                else:
                    print("Utilizador não encontrado.")
        
        except ValueError:
             print("Erro: O ID deve ser um número.")
        except sqlite3.Error as e:
             print(f"Erro de base de dados: {e}")
        
    @staticmethod
    def criar_admin():
        """
        Cria um novo utilizador administrador.
        
        :return: None
        :rtype: None
         
        """
        username = input("Qual o username?: ").strip()
        passa_n = getpass.getpass("Insira a sua palavra pass: ")

        if not username:
            print("Erro: Username é obrigatório.")
            return
        if len(passa_n) < 3:
            print("Erro: Password deve ter pelo menos 3 caracteres.")
            return

        user_id = crud_login.create_admin_user(username, passa_n, 60, 170, 1000)
        
        if user_id:
            print(f"Administrador '{username}' criado com sucesso!")
        else:
            print("Erro ao criar administrador.")


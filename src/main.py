import database
import crud_login
import crud_alimentos
import crud_registos
import getpass
import utils
import logging_config # (Passo 5)
from admin import Admin
from user import User
from menus import menu_deslogado, menu_logado, menu_admin, menu_gestao_alimentos, menu_editar_perfil

 
def main():
    # --- SETUP INICIAL ---
    logging_config.setup_logging()
    logging_config.get_logger("Sistema iniciado", detalhes="A verificar tabelas e admin padrão.")
    database.create_tables()
    database.popular_base_dados()

    # --- (Passo 2) Centralizar criação de Admin ---
    # Criar admin padrão se não existir
    try:
        with database.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = 'admin1'")
            if not cursor.fetchone():
                crud_login.create_admin_user("admin1", "123", 60, 170, 1000)
                logging_config.get_logger("Admin padrão criado", detalhes="username: admin1")
    except Exception as e:
        print(f"Erro crítico ao verificar admin: {e}")
        logging_config.get_logger("Erro crítico", detalhes=f"Falha ao verificar admin: {e}")
        return 
            
    user_logado = None 
    user_obj = None

    # --- LOOP PRINCIPAL DA APLICAÇÃO ---
    while True:
        
        # --- ESTADO: DESLOGADO ---
        if user_logado is None:
            choice = menu_deslogado()
            
            match choice:
                case "1": # LOGIN
                    username = input("Username: ")
                    password = getpass.getpass("Password: ")
                    
                    user_logado = crud_login.login(username, password)
 
                    if not user_logado:
                        logging_config.get_logger("Login falhado", detalhes=f"username: {username}")
                        continue
 
                    # Se o login for bem sucedido
                    try:
                        user_logado = dict(user_logado)
                        user_obj = User(
                            username=user_logado["username"],
                            peso_kg=user_logado.get("peso_kg"),
                            altura_cm=user_logado.get("altura_cm"),
                            objetivo_calorias=user_logado.get("objetivo_calorias"),
                        )
                        logging_config.get_logger("Login sucesso", user_id=user_logado['user_id'], detalhes=f"username: {username}")
                    except Exception as e:
                        print(f"Erro ao carregar perfil de utilizador: {e}")
                        logging_config.get_logger("Erro de perfil", user_id=user_logado['user_id'], detalhes=f"{e}")
                        user_logado = None
 
                case '2': # REGISTAR NOVO UTILIZADOR (Passo 7)
                    print("\n--- Novo Registo de Utilizador ---")
                    username = input("Username*: ").strip()
                    password = getpass.getpass("Password*: ")
                    
                    # Validações básicas (Passo 7)
                    if not username:
                        print("Erro: Username é obrigatório.")
                        continue
                    if len(password) < 3:
                        print("Erro: Password deve ter pelo menos 3 caracteres.")
                        continue
                    
                    try:
                        peso_kg = float(input("Qual o seu peso (kg)? "))
                        altura_cm = int(input("Qual a sua altura em cm? "))
                        objetivo_calorias = int(input("Qual o seu objetivo de calorias diárias? "))

                        # Validações com a classe User (Passo 7)
                        temp_user = User(
                            username="temp_valid", # username temporário para validar
                            peso_kg=peso_kg,
                            altura_cm=altura_cm,
                            objetivo_calorias=objetivo_calorias
                        )
                        
                        user_id = crud_login.create_user(username, password, peso_kg, altura_cm, objetivo_calorias)
                       
                        if user_id:
                            print(f"Utilizador '{username}' registado com sucesso! Por favor, faça login.")
                            logging_config.get_logger("Novo utilizador", user_id=user_id, detalhes=f"username: {username}")
                           
                    except ValueError as e:
                        print(f"\nErro no registo: {e}\n")
                    except Exception as e:
                        print(f"\nErro inesperado: {e}\n")
           
                case '0':
                    logging_config.get_logger("Sistema desligado")
                    print("Até à próxima!")
                    break
           
                case _:
                    print("Opção inválida. Tente novamente.")
 
        # --- ESTADO: LOGADO ---
        else:
            role = user_logado.get("role")
            is_admin = (str(role).lower() == "admin")
            user_id_logado = user_logado['user_id']
            username_logado = user_logado['username']

            # --- MENU ADMIN ---
            if is_admin:
                choice = menu_admin(username_logado)
                log_detalhes = f"Escolha: {choice}"

                match choice:
                    case '0': # LOGOUT
                        logging_config.get_logger("Logout", user_id=user_id_logado, detalhes=log_detalhes)
                        user_logado = None
                        user_obj = None
                    case '9': 
                        username_pesq = input("Quer ver as informações de que utilizador: ")
                        Admin.pesquisar_user(username_pesq)
                        log_detalhes = f"Pesquisou user: {username_pesq}"
                    case '10':
                        Admin.nr_utilizadores()
                        log_detalhes = "Viu nr. utilizadores"
                    case '11': 
                        Admin.listar_utilizadores()
                        log_detalhes = "Listou utilizadores"
                    case '12':
                        Admin.inserir_em_lote()
                        log_detalhes = "Inseriu alimentos em lote"
                    case '13': 
                        Admin.apagar_em_lote()
                        log_detalhes = "Apagou alimentos em lote"
                    case '14': 
                        Admin.apagar_user()
                        log_detalhes = "Apagou utilizador"
                    case '15': 
                        Admin.criar_admin()
                        log_detalhes = "Criou novo admin"
                    case _:
                        print("Opção inválida. Tente novamente.")
                
                logging_config.get_logger("Menu Admin", user_id=user_id_logado, detalhes=log_detalhes)
                if choice != '0':
                    input("Pressione Enter para continuar...")

            # --- MENU UTILIZADOR NORMAL ---
            else:
                choice = menu_logado(username_logado)
                log_detalhes = f"Escolha: {choice}"

                match choice:
                    case '0': # LOGOUT
                        logging_config.get_logger("Logout", user_id=user_id_logado, detalhes=log_detalhes)
                        user_logado = None
                        user_obj = None
                    
                    case '1': # Registar Refeição
                        print("\n--- 1. Registar Refeição ---")
                        try:
                            print("Lista de Alimentos Disponíveis (ID: Nome):")
                            alimentos = crud_alimentos.get_all_alimentos()
                            if not alimentos:
                                print("Nenhum alimento na base de dados. Adicione no menu 'Gerir Alimentos'.")
                                continue
                                
                            for alimento in alimentos:
                                print(f"  ID {alimento['alimento_id']}: {alimento['nome']}")
                            
                            alimento_id = int(input("\nID do alimento (0 para cancelar): "))
                            
                            if alimento_id == 0:
                                print("Operação cancelada.")
                            else:
                                # Validar se o ID existe
                                if not next((a for a in alimentos if a['alimento_id'] == alimento_id), None):
                                    print("Erro: ID do alimento não existe.")
                                    continue
                                
                                quantidade = float(input("Quantidade (em gramas): "))
                                if quantidade <= 0:
                                    print("Erro: Quantidade deve ser positiva.")
                                    continue
                                
                                tipo_refeicao = input("Tipo de refeição (ex: Pequeno-almoço): ").strip()
                                if not tipo_refeicao:
                                    tipo_refeicao = "N/A" # Default
                                
                                crud_registos.create_registo(user_id_logado, alimento_id, quantidade, tipo_refeicao)
                                log_detalhes = f"Criou registo: {alimento_id}, {quantidade}g"

                        except ValueError:
                            print("Erro: ID e quantidade devem ser números.")
                        except Exception as e:
                            print(f"Ocorreu um erro: {e}")

                    case '2': # Ver Diário
                        print("\n--- 2. Ver Diário ---")
                        data_filtro = input("Ver que dia? (AAAA-MM-DD, deixe em branco para ver todos; 0 para cancelar): ").strip()
                        if data_filtro == "0":
                            print("Operação cancelada.")
                        else:
                            registos = crud_registos.get_registos_by_user(user_id_logado, data_filtro or None)
                            log_detalhes = f"Viu diário (filtro: {data_filtro})"
                            
                            if not registos:
                                print("Nenhum registo encontrado.")
                            else:
                                total_cal = 0
                                total_prot = 0
                                for reg in registos:
                                    print(f"\nID Registo: {reg['registo_id']} ({reg['tipo_refeicao']})")
                                    print(f"  Data: {reg['data_registo']}")
                                    print(f"  Alimento: {reg['alimento_nome']} ({reg['quantidade_gramas']}g)")
                                    print(f"  Calorias: {reg['calorias_total']:.1f} kcal")
                                    total_cal += reg['calorias_total']
                                    total_prot += reg['proteinas_total']
                                
                                print("-" * 20)
                                print(f"TOTAL: {total_cal:.1f} kcal | {total_prot:.1f}g Proteína")
                        
                    case '3': # Editar Registo
                        print("\n--- 3. Editar Registo ---")
                        try:
                            registo_id = int(input("ID do registo a editar (0 para cancelar): "))
                            if registo_id == 0:
                                continue
                                
                            nova_quantidade = float(input("Nova quantidade (em gramas): "))
                            novo_tipo = input("Novo tipo de refeição: ").strip()
                            if not novo_tipo:
                                novo_tipo = "N/A"
                            
                            if nova_quantidade <= 0:
                                print("Erro: Quantidade deve ser positiva.")
                                continue
                                
                            crud_registos.update_registo(registo_id, user_id_logado, nova_quantidade, novo_tipo)
                            log_detalhes = f"Editou registo: {registo_id}"

                        except ValueError:
                            print("Erro: ID e quantidade devem ser números.")

                    case '4': # Remover Registo
                        print("\n--- 4. Remover Registo ---")
                        try:
                            registo_id = int(input("ID do registo a apagar (0 para cancelar): "))
                            if registo_id == 0:
                                continue
                            
                            confirmacao = input("Tem a certeza? (s/N): ").strip().lower()
                            if confirmacao == 's':
                                crud_registos.delete_registo(registo_id, user_id_logado)
                                log_detalhes = f"Apagou registo: {registo_id}"
                            else:
                                print("Operação cancelada.")
                                
                        except ValueError:
                            print("Erro: ID deve ser um número.")

                    case '5': # Gerir Alimentos
                        menu_gestao_alimentos()
                        log_detalhes = "Entrou menu gestão alimentos"

                    case '6': # Ver/Editar Perfil
                        user_logado_atualizado = menu_editar_perfil(user_logado)
                        
                        user_logado = dict(user_logado_atualizado)
                        user_obj = User(
                            username=user_logado["username"],
                            peso_kg=user_logado.get("peso_kg"),
                            altura_cm=user_logado.get("altura_cm"),
                            objetivo_calorias=user_logado.get("objetivo_calorias"),
                        )
                        log_detalhes = "Editou perfil"
                    
                    case '7': # Alterar Password
                        crud_login.recover_password(username_logado)
                        log_detalhes = "Iniciou recuperação de password"
                        # Força o logout por segurança
                        user_logado = None  
                        user_obj = None
                    
                    case '8': # Ver IMC
                        if user_obj and user_obj.peso_kg is not None and user_obj.altura_cm is not None:
                            print(f"\nO seu IMC é: {user_obj.imc} ({user_obj.categoria_imc()})")
                        else:
                            print("\nDados de peso/altura em falta. Edite o seu perfil (Opção 6).")
                        log_detalhes = "Viu IMC"

                    case _:
                        print("Opção inválida. Tente novamente.")
                
                logging_config.get_logger("Menu User", user_id=user_id_logado, detalhes=log_detalhes)
                if user_logado and choice != '0': # Se não fez logout
                    input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
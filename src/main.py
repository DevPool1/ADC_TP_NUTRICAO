import database
import crud_login
import crud_alimentos
import crud_registos
import getpass

from database import get_db_connection
from user import User

from admin import Admin
import utils

def menu_deslogado():
    print("\n--- BEM-VINDO AO NUTRIAPP ---")
    print("1. Fazer Login")
    print("2. Registar Novo Utilizador")
    print("0. Sair")


def menu_logado(username):
    print(f"\n--- BEM-VINDO, {username} ---")
    print("1. Registar Refeição (Create)")
    print("2. Ver Diário (Read)")
    print("3. Editar Registo (Update)")
    print("4. Remover Registo (Delete)")
    print("5. Gerir Alimentos (Sub-menu)")
    print("6. Ver/Editar Perfil")

    print("7. Alterar palavra pass")
    print("8. Ver IMC")

    print("0. Logout")


def menu_admin(username):
    print(f"\n--- ÁREA DE ADMINISTRADOR, {username} ---")
    print("9. Ver informações de um utilizador")
    print("10. Ver quantidade de utilizadores")
    print("11. Listar o nome de todos os utilizadores")
    print("12. Inserir Alimentos em lote")
    print("13. Apagar Alimentos em lote")
    print("14. Apagar Utilizador")
    print("15. Criar conta de administrador")
    print("0. Logout")


def menu_gestao_alimentos():
    while True:
        print("\n--- 5. Gestão de Alimentos ---")
        print("1. Adicionar novo alimento (Create)")
        print("2. Listar todos os alimentos (Read)")
        print("3. Pesquisar alimento por nome (Read)")
        print("4. Atualizar um alimento (Update)")
        print("5. Apagar um alimento (Delete)")
        print("0. Voltar ao Menu Principal")
        
        choice = input("Escolha uma opção: ")

        if choice == '1':
            print("\nAdicionar Novo Alimento:")
            try:
                nome = input("Nome do alimento: ")
                calorias = int(input("Calorias (por 100g): "))
                proteinas = float(input("Proteínas (por 100g): "))
                hidratos = float(input("Hidratos (por 100g): "))
                gorduras = float(input("Gorduras (por 100g): "))
                crud_alimentos.create_alimento(nome, calorias, proteinas, hidratos, gorduras)
            except ValueError:
                print("Erro: Valores numéricos inválidos.")
        
        elif choice == '2':
            print("\nLista de Todos os Alimentos:")
            alimentos = crud_alimentos.get_all_alimentos()
            if not alimentos:
                print("Nenhum alimento na base de dados.")
            for alimento in alimentos:
                print(f"ID {alimento['alimento_id']}: {alimento['nome']} ({alimento['calorias']} kcal)")
    
        elif choice == '0':
            break
        
        else:
            print("Opção inválida.")
        
        input("\nPressione Enter para continuar...")


def menu_editar_perfil(user_info):
    """
    Mostra o sub-menu para ver e editar o perfil do utilizador.
    """
    user_id = user_info['user_id']

    user_data = crud_login.get_UserById(user_id) 

    while True:
        print("\n--- 6. Ver/Editar Perfil ---")
        print(f"Username: {user_data['username']}")
        print(f"Peso: {user_data['peso_kg']} kg")
        print(f"Altura: {user_data['altura_cm']} cm")
        print(f"Objetivo: {user_data['objetivo_calorias']} kcal/dia")
        print("\nO que deseja fazer?")
        print("1. Editar Peso")
        print("2. Editar Altura")
        print("3. Editar Objetivo de Calorias")
        print("4. Editar Username")
        print("0. Voltar ao Menu Principal")

        choice = input("Escolha uma opção: ")

        try:
            novo_username = user_data['username']
            novo_peso = user_data['peso_kg']
            novo_altura = user_data['altura_cm']
            novo_objetivo = user_data['objetivo_calorias']

            match choice:
                case '1':
                    novo_peso = float(input(f"Novo peso (actual: {novo_peso}): "))
                case '2':
                    novo_altura = int(input(f"Nova altura (actual: {novo_altura}): "))
                case '3':
                    novo_objetivo = int(input(f"Novo objectivo (actual: {novo_objetivo}): "))
                case '4':
                    novo_username = input(f"Novo username (actual: {novo_username}): ")
                case '0':

                    break
                case _:
                    print("Opção inválida.")
                    continue


            if choice in ['1', '2', '3', '4']:
                crud_login.update_user(user_id, novo_username, novo_peso, novo_altura, novo_objetivo)
                print("Perfil actualizado com sucesso!")
                user_data = crud_login.get_UserById(user_id)
                input("Pressione Enter para continuar...")

        except ValueError:
            print("Erro: Valor numérico inválido.")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")


def main():
    database.create_tables() 
    database.popular_base_dados()
    passa = utils.hash_password("123")
    sql_admin = """ INSERT OR IGNORE INTO users (username, password_hash, peso_kg, altura_cm, objetivo_calorias, role)
            VALUES (?, ?, ?, ?, ?, ?);"""

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql_admin, ("admin1", passa, 60, 170, 1000, "admin"))
        conn.commit()
            
    user_logado = None 
    user_obj = None

    while True:
        if user_logado is None:
            menu_deslogado()
            choice = input("Escolha uma opção: ")
            match choice:
                case "1":
                    username = input("Username: ")
                    password = getpass.getpass("Password: ")
                    user_logado = crud_login.login(username, password)


                    if not user_logado:
                        continue

                    try:
                        user_logado = dict(user_logado)
                    except TypeError:
                        pass

                    user_obj = User(
                        username=user_logado["username"],
                        peso_kg=user_logado.get("peso_kg"),
                        altura_cm=user_logado.get("altura_cm"),
                        objetivo_calorias=user_logado.get("objetivo_calorias"),
                    )


                case '2':
                    print("\n--- Novo Registo de Utilizador ---")
                    username = input("Username*: ")
                    password = getpass.getpass("Password*: ")
                    
                    try:
                        peso_kg = float(input("Qual o seu peso (ex: 70.5)? "))
                        altura_cm = int(input("Qual a sua altura em cm (ex: 175)? "))
                        objetivo_calorias = int(input("Qual o seu objectivo de calorias diárias? "))
                    except ValueError:
                        print("Erro: Peso, altura e calorias devem ser números.")
                        continue 

                    user_id = crud_login.create_user(username, password, peso_kg, altura_cm, objetivo_calorias)
                    
                    if user_id:
                        print(f"Utilizador '{username}' registado com sucesso! Por favor, faça login.")
            
                case '0':
                    print("Até à próxima!")
                    break 
            
                case _:
                    print("Opção inválida. Tente novamente.")

        else:
            role = user_logado.get("role")
            is_admin = (str(role).lower() == "admin")
            user_id_logado = user_logado['user_id']

            if is_admin:
                # --------- MENU ADMIN ---------
                menu_admin(user_logado['username'])
                choice = input("Escolha uma opção: ")

                match choice:
                    case '0':
                        print(f"Até à próxima, {user_logado['username']}!")
                        user_logado = None
                        user_obj = None

                    case '9':
                        username_pesq = input("Quer ver as informações de que utilizador: ")
                        Admin.pesquisar_user(username_pesq)
                        input("Pressione Enter para continuar...")

                    case '10':
                        Admin.nr_utilizadores()
                        input("Pressione Enter para continuar...")

                    case '11':
                        Admin.listar_utilizadores()
                        input("Pressione Enter para continuar...")

                    case '12':
                        Admin.inserir_em_lote()
                        input("Pressione Enter para continuar...")

                    case '13':
                        Admin.apagar_em_lote()
                        input("Pressione Enter para continuar...")


                    case '14':
                        Admin.apagar_user()
                        input("Pressione Enter para continuar...")

                    case '15':
                        Admin.criar_admin()
                        input("Pressione Enter para continuar...")
                    case _:
                        print("Opção inválida. Tente novamente.")
                        input("Pressione Enter para continuar...")

            else:
                # --------- MENU UTILIZADOR NORMAL ---------
                menu_logado(user_logado['username']) 
                choice = input("Escolha uma opção: ")

                match choice:
                    case '0':
                        print(f"Até à próxima, {user_logado['username']}!")
                        user_logado = None
                        user_obj = None
                    
                    case '1':
                        print("\n--- 1. Registar Refeição ---")
                        try:
                            print("Lista de Alimentos Disponíveis: ")
                            print("Digite 0 para cancelar")

                            
                            alimentos = crud_alimentos.get_all_alimentos()
                            for alimento in alimentos:
                                print(f"  ID {alimento['alimento_id']}: {alimento['nome']}")
                        
                            alimento_id = int(input("ID do alimento que consumiu (0 para cancelar): "))
                            
                            if alimento_id == 0:
                                print("Operação cancelada.")
                            else:
                                quantidade = float(input("Quantidade (em gramas): "))
                                tipo_refeicao = input("Tipo de refeição (ex: Pequeno-almoço): ")
                                crud_registos.create_registo(user_id_logado, alimento_id, quantidade, tipo_refeicao)

                        except ValueError:
                            print("Erro: ID e quantidade devem ser números.")
                        except Exception as e:
                            print(f"Ocorreu um erro: {e}")
                        input("Pressione Enter para continuar...")

                    case '2':
                        print("\n--- 2. Ver Diário ---")
                        data_filtro = input("Ver que dia? (AAAA-MM-DD, deixe em branco para ver todos; 0 para cancelar): ")
                        if data_filtro == "0":
                            print("Operação cancelada.")
                        else:
                            registos = crud_registos.get_registos_by_user(user_id_logado, data_filtro or None)
                            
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
                        input("Pressione Enter para continuar...")

                    case '3':
                        print("\n--- 3. Editar Registo ---")
                        try:
                            registo_id = int(input("ID do registo que deseja editar: "))
                            nova_quantidade = float(input("Nova quantidade (em gramas): "))
                            novo_tipo = input("Novo tipo de refeição: ")
                            
                            crud_registos.update_registo(registo_id, user_id_logado, nova_quantidade, novo_tipo)
                        except ValueError:
                            print("Erro: ID e quantidade devem ser números.")
                        input("Pressione Enter para continuar...")

                    case '4':
                        print("\n--- 4. Remover Registo ---")
                        try:
                            registo_id = int(input("ID do registo que deseja apagar: "))
                            crud_registos.delete_registo(registo_id, user_id_logado)
                        except ValueError:
                            print("Erro: ID deve ser um número.")
                        input("Pressione Enter para continuar...")

                    case '5':
                        menu_gestao_alimentos()

                    case '6':
                        menu_editar_perfil(user_logado)

                        user_logado = crud_login.get_UserById(user_logado['user_id'])
                        try:
                            user_logado = dict(user_logado)
                        except TypeError:
                            pass

                        user_obj = User(
                            username=user_logado["username"],
                            peso_kg=user_logado.get("peso_kg"),
                            altura_cm=user_logado.get("altura_cm"),
                            objetivo_calorias=user_logado.get("objetivo_calorias"),
                        )
                    
                    case '7':
                        crud_login.recover_password(user_logado['username'])
                        user_logado = None  
                        user_obj = None
                    
                    case '8':
                        if user_obj and user_obj.peso_kg is not None and user_obj.altura_cm is not None:
                            print(f"IMC: {user_obj.imc} ({user_obj.categoria_imc()})")
                        else:
                            print("Dados de peso/altura em falta.")
                        input("Pressione Enter para continuar...")

                    case _:
                        print("Opção inválida. Tente novamente.")
                        user_logado = crud_login.get_UserById(user_logado['user_id']) 


if __name__ == "__main__":
    main()
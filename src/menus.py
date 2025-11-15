import crud_login
import crud_alimentos
import crud_registos
import getpass
from user import User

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


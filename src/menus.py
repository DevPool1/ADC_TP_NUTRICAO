import crud_login
import crud_alimentos
import utils
import getpass
from user import User



def menu_deslogado():
    """
    Mostra o menu principal para utilizadores não autenticados.
    
    :return: Opção escolhida pelo utilizador.
    :rtype: str

    """
    utils.clear_screen()

    print("\n--- BEM-VINDO AO NUTRIAPP ---")
    print("1. Fazer Login")
    print("2. Registar Novo Utilizador")
    print("0. Sair")
    return input("Escolha uma opção: ").strip()

def menu_logado(username):
    """
    Mostra o menu principal para utilizadores autenticados.
    
    :param username: Nome do utilizador autenticado.
    :type username: str
    :return: Opção escolhida pelo utilizador.
    :rtype: str

    """
    utils.clear_screen()

    print(f"\n--- BEM-VINDO, {username} ---")
    print("1. Registar Refeição")
    print("2. Ver Diário")
    print("3. Editar Registo")
    print("4. Remover Registo")
    print("5. Gerir Alimentos")
    print("6. Ver/Editar Perfil")
    print("7. Alterar palavra pass")
    print("8. Ver IMC")
    print("0. Logout")
    return input("Escolha uma opção: ").strip()

def menu_admin(username):

    """
    Mostra o menu principal para utilizadores administradores.
    
    :param username: Nome do utilizador administrador.
    :type username: str
    :return: Opção escolhida pelo utilizador.
    :rtype: str
    
    """
    utils.clear_screen()

    print(f"\n--- ÁREA DE ADMINISTRADOR, {username} ---")
    print("9. Ver informações de um utilizador")
    print("10. Ver quantidade de utilizadores")
    print("11. Listar o nome de todos os utilizadores")
    print("12. Inserir Alimentos em lote")
    print("13. Apagar Alimentos em lote")
    print("14. Apagar Utilizador")
    print("15. Criar conta de administrador")
    print("0. Logout")
    return input("Escolha uma opção: ").strip()


def menu_editar_perfil(user_info):
    """
    Mostra o sub-menu para ver e editar o perfil do utilizador.
    (Lógica mantida aqui, pois é um loop de sub-menu)

    :param user_info: Dicionário com as informações do utilizador autenticado.
    :type user_info: dict
    :return: Dicionário atualizado com as informações do utilizador.
    :rtype: dict

    """

    utils.clear_screen()

    user_id = user_info['user_id']
    
    while True:
        user_data = crud_login.get_UserById(user_id)
        if not user_data:
            print("Erro: Utilizador não encontrado.")
            break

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
 
        choice = input("Escolha uma opção: ").strip()
 
        try:
            temp_user = User(
                username=user_data['username'],
                peso_kg=user_data['peso_kg'],
                altura_cm=user_data['altura_cm'],
                objetivo_calorias=user_data['objetivo_calorias']
            )

            novo_username = temp_user.username
            novo_peso = temp_user.peso_kg
            novo_altura = temp_user.altura_cm
            novo_objetivo = temp_user.objetivo_calorias
 
            match choice:
                case '1':
                    novo_peso = float(input(f"Novo peso (actual: {novo_peso}): "))
                    temp_user.peso_kg = novo_peso 
                case '2':
                    novo_altura = int(input(f"Nova altura (actual: {novo_altura}): "))
                    temp_user.altura_cm = novo_altura 
                case '3':
                    novo_objetivo = int(input(f"Novo objectivo (actual: {novo_objetivo}): "))
                    temp_user.objetivo_calorias = novo_objetivo 
                case '4':
                    novo_username = input(f"Novo username (actual: {novo_username}): ").strip()
                    temp_user.username = novo_username 
                case '0':
                    break
                case _:
                    print("Opção inválida.")
                    continue

            if choice in ['1', '2', '3', '4']:
                crud_login.update_user(user_id, novo_username, novo_peso, novo_altura, novo_objetivo)
                print("Perfil actualizado com sucesso!")
                input("Pressione Enter para continuar...")
 
        except ValueError as e:
            print(f"Erro: Valor inválido - {e}")
            input("Pressione Enter para continuar...")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")
            input("Pressione Enter para continuar...")
    
    return crud_login.get_UserById(user_id)


def menu_gestao_alimentos():
    """
    Menu completo para Gerir Alimentos

    :return: A opçao escolhida
    :rtype: str

    """
    print("\n--- 5. Gestão de Alimentos ---")
    print("1. Adicionar novo alimento")
    print("2. Listar todos os alimentos")
    print("3. Pesquisar alimento por nome")
    print("4. Atualizar um alimento")
    print("5. Apagar um alimento")
    print("0. Voltar ao Menu Principal")
    
    return input("Escolha uma opção: ").strip()

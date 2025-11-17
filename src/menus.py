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
    print("7. Ver IMC")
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
    print("1. Ver informações de um utilizador")
    print("2. Ver quantidade de utilizadores")
    print("3. Listar o nome de todos os utilizadores")
    print("4. Inserir Alimentos em lote")
    print("5. Apagar Alimentos em lote")
    print("6. Apagar Utilizador")
    print("7. Criar conta de administrador")
    print("0. Logout")
    return input("Escolha uma opção: ").strip()


def menu_editar_perfil(user_data):
    """
    Mostra o sub-menu para ver e editar o perfil do utilizador.
    (Lógica mantida aqui, pois é um loop de sub-menu)

    :param user_info: Dicionário com as informações do utilizador autenticado.
    :type user_info: dict
    :return: Dicionário atualizado com as informações do utilizador.
    :rtype: dict

    """

    utils.clear_screen()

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
    print("5. Alterar palavra-passe")
    print("0. Voltar ao Menu Principal")

    return input("Escolha uma opção: ").strip()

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

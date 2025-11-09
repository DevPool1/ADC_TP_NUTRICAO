import database
import crud_login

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
    print("0. Logout")

def main():
    database.create_tables() 
    user_logado = None 

    while True:
        if user_logado is None:
            
            menu_deslogado()
            choice = input("Escolha uma opção: ")

            if choice == '1':
                username = input('Username: ')
                password = input("Password: ")
                user_logado = crud_login.login(username, password)
            
            elif choice == '2':
                print("\n--- Novo Registo de Utilizador ---")
                username = input("Username*: ")
                password = input("Password*: ")
                
                try:
                    peso_kg = float(input("Qual o seu peso (ex: 70.5)? "))
                    altura_cm = int(input("Qual a sua altura em cm (ex: 175)? "))
                    objetivo_calorias = int(input("Qual o seu objetivo de calorias diarias? "))
                except ValueError:
                    print("Erro: Peso, altura e calorias devem ser números.")
                    continue 

                user_id = crud_login.create_user(username, password, peso_kg, altura_cm, objetivo_calorias)
                
                if user_id:
                    print(f"Utilizador '{username}' registado com sucesso! Por favor, faça login.")
            
            elif choice == '0':
                print("Até à próxima!")
                break 
            
            else:
                print("Opção inválida. Tente novamente.")

        else:
            menu_logado(user_logado['username']) 
            choice = input("Escolha uma opção: ")

            if choice == '0':
                print(f"Até à próxima, {user_logado['username']}!")
                user_logado = None
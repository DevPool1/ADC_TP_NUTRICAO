import database
import crud_login
import crud_alimentos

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
            
            elif choice == '5':
                
                menu_gestao_alimentos()

            else:
                print("Funcionalidade ainda não implementada.")
                input("Pressione Enter para continuar...")
                
if __name__ == "__main__":
    main()
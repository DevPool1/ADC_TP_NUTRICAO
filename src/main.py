import database
import apagarRegistoDiario

def main_menu():
    print("1. Login")
    print("2. Registar")

def main():
    database.create_tables()
    print("Bem-vindo ao NutriApp!")
    
    while True:
        main_menu()
        choice = input("Escolha uma opção: ")
        if choice == '0':
            break
        elif choice == '1':
            print("Apagar um registo diário")
            try:
                registo_id = int(input("Insira o ID do registo a apagar: "))
            except ValueError:
                print("ID inválido. Use um número inteiro.")
                continue

            user_input = input("Insira o user_id do utilizador")
            if user_input.strip() == "":
                user_id = None
            else:
                try:
                    user_id = int(user_input)
                except ValueError:
                    print("user_id inválido. Use um número inteiro.")
                    continue

            try:
                deleted = apagarRegistoDiario.delete_registo_by_id(registo_id, user_id=user_id)
            except PermissionError as e:
                print("Erro de permissão:", e)
                continue

            if deleted:
                print(f"Registo {registo_id} apagado com sucesso.")
            else:
                print(f"Registo {registo_id} não encontrado.")


if __name__ == "__main__":
    main()
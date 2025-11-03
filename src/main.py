import database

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

if __name__ == "__main__":
    main()
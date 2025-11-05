import database
from database import *
from crud_login import * 
from database import create_tables

def main_menu():
    print("Bem vindo")
    print("1. Login")
    print("2. Registar")
    

def main():
    
    print("Bem-vindo ao NutriApp!")
    
    create_tables()
    print("--- A testar CRUD de Utilizador ---")
    
    while True:
        main_menu()
        choice = input("Escolha uma opção: ")
        if choice == '1':
            username = input('Qual é o seu username?')
            password = input("Qual a sua palavra passe?")
            logged = login(username, password)
            break
        elif choice == '2':
            print("Os campos assinalados com * são obrigatorios")
            username = input("Qual é o seu username?")
            password = input("Qual a sua palavra passe?")
            peso_kg = float(input("Qual o seu peso?"))
            altura_cm = float(input("Qual a sua altura_cm? "))
            objetivo_calorias = float(input("Qual o seu objetivo calorias diarias?"))
            
            user = create_user(username, password, peso_kg, altura_cm, objetivo_calorias)
            break
            
            

if __name__ == "__main__":
    main()
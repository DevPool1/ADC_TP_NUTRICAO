from src.database.queries import DatabaseQueries
from src.services.nutrition_calculator import NutritionCalculator

class menuUser
    """
    Interface de linha de comando.
    """

    def __init__(self):
        """Inicializa a CLI."""
        self.db = DatabaseQueries()
        self.calculator = NutritionCalculator()
        self.current_user = None

        # Inicializar base de dados
        self.db.create_tables()

    def run(self):
        """Executa o loop principal"""
        print("Aqui poderás gerir utilizadores, alimentos e refeições.")
        print()

        while True:
            self.show_main_menu()
            choice = input("\nEscolha uma opção: ").strip()

            if choice == "1":
                self.manage_foods()
            elif choice == "2":
                self.manage_meals()
            elif choice == "3":
                print("\nObrigado por usar a Aplicação de Nutrição!")
                break
            else:
                print("\nOpção inválida. Tente novamente.")  

    def show_main_menu(self):
        """Exibe o menu principal."""
        print("\n" + "=" * 50)
        print("MENU PRINCIPAL")
        print("=" * 50)
        print()
        print("1. Calculadora Indice de massa Corporal (IMC)")
        print("2. Gerir Refeições")
        print("3. Sair")
        
    def manage_meals(self):
        """Menu de gestão de refeições."""
        while True:
            print("\n" + "=" * 50)
            print("GESTÃO DE REFEIÇÕES")
            print("=" * 50)
            print()
            print("1. Listar refeições")
            print("2. Criar refeição")
            print("3. Ver refeição")
            print("4. Atualizar refeição")
            print("5. Eliminar refeição")
            print("6. Voltar ao menu principal")

            choice = input("\nEscolha uma opção: ").strip()

            if choice == "1":
                self.list_meals()
            elif choice == "2":
                self.create_meal()
            elif choice == "3":
                self.view_meal()
            elif choice == "4":
                self.update_meal()
            elif choice == "5":
                self.delete_meal()
            elif choice == "6":
                break
            else:
                print("\nOpção inválida. Tente novamente.")
            

    def create_meal(self):
        """Cria uma nova refeição."""
        print("\n" + "=" * 50)
        print("CRIAR REFEIÇÃO")
        print("=" * 50)

        try:
            user_id = int(input("\nID do utilizador: "))

            print("\nTipo de refeição:")
            print("1. Pequeno-almoço")
            print("2. Almoço")
            print("3. Jantar")
            print("4. Lanche")
            meal_type_choice = input("Escolha: ").strip()

            meal_type_map = {"1": "Pequeno-almoço", "2": "Almoço", "3": "Jantar", "4": "Lanche"}
            meal_type = meal_type_map.get(meal_type_choice, "Outro")

            meal_date = input("Data (YYYY-MM-DD): ").strip()
            meal_time = input("Hora (HH:MM) [opcional]: ").strip() or None
            notes = input("Notas [opcional]: ").strip() or None

            meal_data = {
                "user_id": user_id,
                "meal_type": meal_type,
                "meal_date": meal_date,
                "meal_time": meal_time,
                "notes": notes,
            }

            meal_id = self.db.insert_meal(meal_data)
            print(f"\n✓ Refeição criada com sucesso! ID: {meal_id}")

        except ValueError as e:
            print(f"\nErro: Valor inválido. {e}")
        except Exception as e:
            print(f"\nErro ao criar refeição: {e}")

        input("\nPressione Enter para continuar...")
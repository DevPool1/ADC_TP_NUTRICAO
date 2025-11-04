#from src.database.queries import DatabaseQueries
#from src.services.nutrition_calculator import NutritionCalculator

class menuAdmin:
    
    """
    Interface de linha de comando para a aplicação de nutrição.
    """

    def __init__(self):
        """Inicializa a CLI."""
        self.db = DatabaseQueries()
        self.calculator = NutritionCalculator()
        self.current_user = None

        # Inicializar base de dados
        self.db.create_tables()

    def run(self):
        """Executa o loop principal da CLI."""
        print("Bem-vindo à Aplicação de Nutrição!")
        print()

        while True:
            self.show_main_menu()
            choice = input("\nEscolha uma opção: ").strip()

            if choice == "1":
                self.manage_users()
            elif choice == "2":
                self.manage_foods()
            elif choice == "3":               
                self.manage_meals()
            elif choice == "4":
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
                print("1. Gerir Utilizadores (CRUD)")
                print("2. Gerir Alimentos (CRUD)")
                print("3. Gerir Refeições (CRUD)")
                print("4. Sair")

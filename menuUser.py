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

    def list_foods(self):
        """Lista todos os alimentos."""
        print("\n" + "=" * 50)
        print("LISTA DE ALIMENTOS")
        print("=" * 50)

        foods = self.db.list_foods()

        if not foods:
            print("\nNão há alimentos registados.")
        else:
            for food in foods:
                print(f"\nID: {food['id']}")
                print(f"Nome: {food['name']}")
                print(f"Categoria: {food['category']}")
                print(f"Calorias: {food['calories']} kcal (por {food['serving_size']}g)")
                print(
                    f"Proteínas: {food['protein']}g | Carbohidratos: {food['carbohydrates']}g | Gorduras: {food['fats']}g"
                )
                print("-" * 50)

        input("\nPressione Enter para continuar...")
        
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

    def list_meals(self):
        """Lista todas as refeições."""
        print("\n" + "=" * 50)
        print("LISTA DE REFEIÇÕES")
        print("=" * 50)

        user_filter = input("\nID do utilizador (deixe em branco para todos): ").strip()
        user_id = int(user_filter) if user_filter else None

        meals = self.db.list_meals(user_id)

        if not meals:
            print("\nNão há refeições registadas.")
        else:
            for meal in meals:
                print(f"\nID: {meal['id']}")
                print(f"Utilizador ID: {meal['user_id']}")
                print(f"Tipo: {meal['meal_type']}")
                print(f"Data: {meal['meal_date']}")
                print(f"Hora: {meal['meal_time'] or 'N/A'}")
                print(f"Notas: {meal['notes'] or 'N/A'}")
                print("-" * 50)

    def view_meal(self):
        """Visualiza uma refeição específica."""
        print("\n" + "=" * 50)
        print("VER REFEIÇÃO")
        print("=" * 50)

        try:
            meal_id = int(input("\nID da refeição: "))
            meal = self.db.get_meal_by_id(meal_id)

            if meal:
                print(f"\nID: {meal['id']}")
                print(f"Utilizador ID: {meal['user_id']}")
                print(f"Tipo: {meal['meal_type']}")
                print(f"Data: {meal['meal_date']}")
                print(f"Hora: {meal['meal_time'] or 'N/A'}")
                print(f"Notas: {meal['notes'] or 'N/A'}")
                print(f"Criado em: {meal['created_at']}")
            else:
                print(f"\nRefeição com ID {meal_id} não encontrada.")

        except ValueError:
            print("\nErro: ID inválido.")
        except Exception as e:
            print(f"\nErro: {e}")

        input("\nPressione Enter para continuar...")

    def update_meal(self):
        """Atualiza uma refeição existente."""
        print("\n" + "=" * 50)
        print("ATUALIZAR REFEIÇÃO")
        print("=" * 50)

        try:
            meal_id = int(input("\nID da refeição: "))
            meal = self.db.get_meal_by_id(meal_id)

            if not meal:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
                input("\nPressione Enter para continuar...")
                return

            print("\nDados atuais:")
            print(f"Tipo: {meal['meal_type']}")
            print(f"Data: {meal['meal_date']}")
            print(f"Hora: {meal['meal_time'] or 'N/A'}")

            print("\nDeixe em branco para manter o valor atual.")

            meal_data = {}

            meal_type = input(f"\nNovo tipo [{meal['meal_type']}]: ").strip()
            if meal_type:
                meal_data["meal_type"] = meal_type

            meal_date = input(f"Nova data [{meal['meal_date']}]: ").strip()
            if meal_date:
                meal_data["meal_date"] = meal_date

            meal_time = input(f"Nova hora [{meal['meal_time'] or 'N/A'}]: ").strip()
            if meal_time:
                meal_data["meal_time"] = meal_time

            notes = input(f"Novas notas [{meal['notes'] or 'N/A'}]: ").strip()
            if notes:
                meal_data["notes"] = notes

            if meal_data:
                if self.db.update_meal(meal_id, meal_data):
                    print("\n✓ Refeição atualizada com sucesso!")
                else:
                    print("\nErro ao atualizar refeição.")
            else:
                print("\nNenhuma alteração realizada.")

        except ValueError:
            print("\nErro: Valor inválido.")
        except Exception as e:
            print(f"\nErro: {e}")

        input("\nPressione Enter para continuar...")

    def delete_meal(self):
        """Elimina uma refeição."""
        print("\n" + "=" * 50)
        print("ELIMINAR REFEIÇÃO")
        print("=" * 50)

        try:
            meal_id = int(input("\nID da refeição: "))
            meal = self.db.get_meal_by_id(meal_id)

            if not meal:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
                input("\nPressione Enter para continuar...")
                return

            print(f"\nRefeição: {meal['meal_type']} - {meal['meal_date']}")
            confirm = input("Tem certeza que deseja eliminar? (s/N): ").strip().lower()

            if confirm == "s":
                if self.db.delete_meal(meal_id):
                    print("\n✓ Refeição eliminada com sucesso!")
                else:
                    print("\nErro ao eliminar refeição.")
            else:
                print("\nOperação cancelada.")

        except ValueError:
            print("\nErro: ID inválido.")
        except Exception as e:
            print(f"\nErro: {e}")

        input("\nPressione Enter para continuar...")


        input("\nPressione Enter para continuar...")
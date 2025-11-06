from src.database.queries import DatabaseQueries
from src.services.nutrition_calculator import NutritionCalculator


class MenuUser:
    """Interface de linha de comando."""

    def __init__(self):
        self.db = DatabaseQueries()
        self.calculator = NutritionCalculator()
        self.db.create_tables()

    # ------------------------ Utilitários ------------------------

    def _header(self, titulo):
        print("\n" + "=" * 50)
        print(titulo.upper())
        print("=" * 50)

    def _pausa(self):
        input("\nPrima Enter para continuar...")

    # ------------------------ Loop principal ------------------------

    def run(self):
        print("Aqui poderás gerir utilizadores, alimentos e refeições.\n")
        while True:
            self.show_main_menu()
            choice = input("\nEscolhe uma opção: ").strip()
            if choice == "1":
                self.calculadora_imc()
            elif choice == "2":
                self.manage_meals()
            elif choice == "3":
                print("\nObrigado por usar a Aplicação de Nutrição!")
                break
            else:
                print("\nOpção inválida. Tenta novamente.")

    def show_main_menu(self):
        self._header("Menu principal")
        print("1. Calculadora Índice de Massa Corporal (IMC)")
        print("2. Gerir Refeições")
        print("3. Sair")

    # ------------------------ Refeições ------------------------

    def manage_meals(self):
        while True:
            self._header("Gestão de refeições")
            print("1. Listar refeições")
            print("2. Criar refeição")
            print("3. Ver refeição")
            print("4. Actualizar refeição")
            print("5. Eliminar refeição")
            print("6. Voltar ao menu principal")

            choice = input("\nEscolhe uma opção: ").strip()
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
                print("\nOpção inválida. Tenta novamente.")

    def list_meals(self):
        self._header("Lista de refeições")
        user_filter = input("\nID do utilizador (vazio = todos): ").strip()
        user_id = None
        if user_filter:
            try:
                user_id = int(user_filter)
            except ValueError:
                print("\nAviso: ID inválido; a listar todas as refeições.")

        try:
            meals = self.db.list_meals(user_id)
            if not meals:
                print("\nNão há refeições registadas.")
            else:
                for m in meals:
                    print(
                        f"\nID: {m.get('id')}\n"
                        f"Utilizador ID: {m.get('user_id')}\n"
                        f"Tipo: {m.get('meal_type')}\n"
                        f"Data: {m.get('meal_date')}\n"
                        f"Hora: {m.get('meal_time') or 'N/A'}\n"
                        f"Notas: {m.get('notes') or 'N/A'}\n"
                        + "-" * 50
                    )
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

    def view_meal(self):
        self._header("Ver refeição")
        try:
            meal_id = int(input("\nID da refeição: ").strip())
        except ValueError:
            print("\nErro: ID inválido.")
            return self._pausa()

        try:
            meal = self.db.get_meal_by_id(meal_id)
            if meal:
                print(
                    f"\nID: {meal.get('id')}\n"
                    f"Utilizador ID: {meal.get('user_id')}\n"
                    f"Tipo: {meal.get('meal_type')}\n"
                    f"Data: {meal.get('meal_date')}\n"
                    f"Hora: {meal.get('meal_time') or 'N/A'}\n"
                    f"Notas: {meal.get('notes') or 'N/A'}\n"
                    f"Criado em: {meal.get('created_at')}"
                )
            else:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

    def create_meal(self):
        self._header("Criar refeição")
        try:
            user_id = int(input("Utilizador ID: ").strip())
            meal_type = input("Tipo: ").strip()
            meal_date = input("Data (YYYY-MM-DD): ").strip()
            meal_time = input("Hora (HH:MM) [opcional]: ").strip() or None
            notes = input("Notas [opcional]: ").strip() or None

            new_id = self.db.create_meal({
                "user_id": user_id,
                "meal_type": meal_type,
                "meal_date": meal_date,
                "meal_time": meal_time,
                "notes": notes,
            })
            print(f"\n✓ Refeição criada com ID {new_id}.")
        except ValueError:
            print("\nErro: valores inválidos.")
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

    def update_meal(self):
        self._header("Actualizar refeição")
        try:
            meal_id = int(input("\nID da refeição: ").strip())
        except ValueError:
            print("\nErro: ID inválido.")
            return self._pausa()

        try:
            meal = self.db.get_meal_by_id(meal_id)
            if not meal:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
                return self._pausa()

            print("\nDados actuais:")
            print(f"Tipo: {meal.get('meal_type')}")
            print(f"Data: {meal.get('meal_date')}")
            print(f"Hora: {meal.get('meal_time') or 'N/A'}")
            print("\nDeixa em branco para manter o valor actual.")

            dados = {}
            v = input(f"\nNovo tipo [{meal.get('meal_type')}]: ").strip()
            if v:
                dados["meal_type"] = v
            v = input(f"Nova data [{meal.get('meal_date')}]: ").strip()
            if v:
                dados["meal_date"] = v
            v = input(f"Nova hora [{meal.get('meal_time') or 'N/A'}]: ").strip()
            if v:
                dados["meal_time"] = v
            v = input(f"Novas notas [{meal.get('notes') or 'N/A'}]: ").strip()
            if v:
                dados["notes"] = v

            if not dados:
                print("\nNenhuma alteração realizada.")
            else:
                ok = self.db.update_meal(meal_id, dados)
                print("\n✓ Refeição actualizada com sucesso!" if ok else "\nErro ao actualizar refeição.")
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

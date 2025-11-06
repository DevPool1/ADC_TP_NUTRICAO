from src.database.queries import DatabaseQueries
from src.services.nutrition_calculator import NutritionCalculator


class MenuUser:
    """Interface de linha de comando (simples)."""

    def __init__(self):
        self.db = DatabaseQueries()
        self.db.create_tables()

    def run(self):
        print("Gerir refeições (versão simples)\n")
        while True:
            print("\n" + "=" * 50)
            print("MENU")
            print("=" * 50)
            print("1. Criar refeição")
            print("2. Sair")

            choice = input("\nEscolha uma opção: ").strip()
            if choice == "1":
                self.create_meal()
            elif choice == "2":
                print("\nObrigado por usar a Aplicação de Nutrição!")
                break
            else:
                print("\nOpção inválida. Tente novamente.")

    def create_meal(self):
        """Cria uma nova refeição."""
        print("\n" + "=" * 50)
        print("CRIAR REFEIÇÃO")
        print("=" * 50)

        try:
            user_id = int(input("\nID do utilizador: ").strip())

            print("\nTipo de refeição:")
            tipos = ["Pequeno-almoço", "Almoço", "Jantar", "Lanche", "Outro"]
            for i, t in enumerate(tipos, 1):
                print(f"{i}. {t}")
            escolha = input("Escolha: ").strip()

            try:
                idx = int(escolha) - 1
                meal_type = tipos[idx] if 0 <= idx < len(tipos) else "Outro"
            except ValueError:
                meal_type = "Outro"

            meal_date = input("Data (YYYY-MM-DD): ").strip()
            meal_time = input("Hora (HH:MM) [opcional]: ").strip() or None
            notes = input("Notas [opcional]: ").strip() or None

            meal_id = self.db.insert_meal({
                "user_id": user_id,
                "meal_type": meal_type,
                "meal_date": meal_date,
                "meal_time": meal_time,
                "notes": notes,
            })
            print(f"\n✓ Refeição criada com sucesso! ID: {meal_id}")

        except ValueError:
            print("\nErro: valor inválido.")
        except Exception as e:
            print(f"\nErro ao criar refeição: {e}")

        input("\nPrima Enter para continuar...")
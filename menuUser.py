from src.database import get_db_connection, create_tables


class MenuUser:
    def __init__(self):
        create_tables()
        self.db = get_db_connection()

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
                try:
                    self.db.close()
                except Exception:
                    pass
                break
            else:
                print("\nOpção inválida. Tente novamente.")

    def create_meal(self):
        """Cria uma nova refeição usando diretamente src/database.py (sem métodos inexistentes)."""
        print("\n" + "=" * 50)
        print("CRIAR REFEIÇÃO")
        print("=" * 50)

        try:
            user_id = int(input("\nID do utilizador: ").strip())
            alimento_id = int(input("ID do alimento: ").strip())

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
            quantidade = float(input("Quantidade (g): ").strip())
            notes = input("Notas [opcional]: ").strip() or None

            cur = self.db.cursor()
            cur.execute(
                """
                INSERT INTO registos_diarios
                    (user_id, alimento_id, data_registo, quantidade_gramas, tipo_refeicao, notas)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (user_id, alimento_id, meal_date, quantidade, meal_type, notes),
            )
            self.db.commit()
            meal_id = cur.lastrowid

            print(f"\n✓ Refeição criada com sucesso! ID: {meal_id}")

        except ValueError:
            print("\nErro: valor inválido.")
        except Exception as e:
            print(f"\nErro ao criar refeição: {e}")

        input("\nPrima Enter para continuar...")
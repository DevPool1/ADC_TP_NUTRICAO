from database import get_db_connection, create_tables
import sqlite3

class MenuUser:
    def __init__(self):
        """
        Inicializa a classe MenuUser e estabelece a conexão com a base de dados.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None

        """
        self.db = get_db_connection()
        create_tables()

    def _header(self, titulo):
        """
        Mostra um cabeçalho formatado no terminal.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param titulo: Texto do cabeçalho
        :type titulo: str
        :return: None
        :rtype: None

        """
        print("\n" + "=" * 50)
        print(titulo.upper())
        print("=" * 50)

    def _pausa(self):
        """
        Pausa a execução até que o utilizador prima Enter.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None

        """
        input("\nPrima Enter para continuar...")

    def _row_to_dict(self, row, mapping=None):
        """
        Converte uma linha da base de dados para um dicionário, que tem a função de aplicar um mapeamento opcional.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param row: Linha da base de dados
        :type row: sqlite3.Row
        :param mapping: Mapeamento opcional para renomear chaves
        :type mapping: dict, optional
        :return: Dicionário com os dados da linha
        :rtype: dict or None

        """
        if row is None:
            return None
        d = dict(row)
        if 'registo_id' in d:
            d['id'] = d.pop('registo_id')
        return d

    def run(self):
        """
        Executa o menu principal para gerir refeições.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None

        """
        print("Aqui poderás gerir refeições.\n")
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
        """
        Mostra o menu principal.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None

        """
        self._header("Menu principal")
        print("1. Calculadora Índice de Massa Corporal (IMC)")
        print("2. Gerir Refeições")
        print("3. Sair")

    def _db_list_meals(self, user_id=None):
        """
        Lista as refeições da base de dados, com um filtro opcional através do ID de utilizador.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param user_id: ID do utilizador para filtrar as refeições, ou None para listar todas
        :type user_id: int or None
        :return: Lista de refeições
        :rtype: list of dict

        """
        cur = self.db.cursor()
        if user_id is None:
            cur.execute("SELECT * FROM registos_diarios ORDER BY data_registo DESC")
            rows = cur.fetchall()
        else:
            cur.execute("SELECT * FROM registos_diarios WHERE user_id = ? ORDER BY data_registo DESC", (user_id,))
            rows = cur.fetchall()
        return [self._row_to_dict(r) for r in rows]

    def _db_get_meal_by_id(self, meal_id):
        """
        Obtém uma refeição da base de dados pelo seu ID.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param meal_id: ID da refeição
        :type meal_id: int
        :return: Dicionário com os dados da refeição ou None se não encontrada
        :rtype: dict or None

        """
        cur = self.db.cursor()
        cur.execute("SELECT * FROM registos_diarios WHERE registo_id = ?", (meal_id,))
        row = cur.fetchone()
        return self._row_to_dict(row)

    def _db_create_meal(self, data):
        """
        Cria uma nova refeição na base de dados.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param data: Dados da refeição
        :type data: dict
        :return: ID da nova refeição
        :rtype: int

        """
        cur = self.db.cursor()
        cur.execute(
            "INSERT INTO registos_diarios (user_id, alimento_id, data_registo, quantidade_gramas, tipo_refeicao) VALUES (?, ?, ?, ?, ?)",
            (data.get("user_id"), data.get("alimento_id"), data.get("data_registo"), data.get("quantidade_gramas"), data.get("tipo_refeicao")),
        )
        self.db.commit()
        return cur.lastrowid

    def _db_update_meal(self, meal_id, data):
        """
        Atualiza uma refeição na base de dados.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param meal_id: ID da refeição a atualizar
        :type meal_id: int
        :param data: Dados a atualizar
        :type data: dict
        :return: True se a atualização foi bem sucedida, False caso contrário
        :rtype: bool

        """
        fields = []
        params = []
        for k in ("user_id", "alimento_id", "data_registo", "quantidade_gramas", "tipo_refeicao"):
            if k in data:
                fields.append(f"{k} = ?")
                params.append(data[k])
        if not fields:
            return False
        params.append(meal_id)
        cur = self.db.cursor()
        cur.execute(f"UPDATE registos_diarios SET {', '.join(fields)} WHERE registo_id = ?", params)
        self.db.commit()
        return cur.rowcount > 0

    def _db_delete_meal(self, meal_id):
        """
        Apaga uma refeição da base de dados.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :param meal_id: ID da refeição a apagar
        :type meal_id: int
        :return: True se foi removido com sucesso, False caso contrário
        :rtype: bool
        
        """
        cur = self.db.cursor()
        cur.execute("DELETE FROM registos_diarios WHERE registo_id = ?", (meal_id,))
        self.db.commit()
        return cur.rowcount > 0

    def manage_meals(self):
        """
        Mostra o menu para gerir refeições.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None
        
        """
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
                self.create_meal() #falta implementar
            elif choice == "3":
                self.view_meal()
            elif choice == "4":
                self.update_meal()
            elif choice == "5":
                self.delete_meal() #falta implementar
            elif choice == "6":
                break
            else:
                print("\nOpção inválida. Tenta novamente.")

    def list_meals(self):
        """
        Faz a listagem das refeições, com um filtro opcional de ID de utilizador.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None
        
        """
        self._header("Lista de refeições")
        user_filter = input("\nID do utilizador (vazio = todos): ").strip()
        user_id = None
        if user_filter:
            try:
                user_id = int(user_filter)
            except ValueError:
                print("\nAviso: ID inválido; a listar todas as refeições.")

        try:
            meals = self._db_list_meals(user_id)
            if not meals:
                print("\nNão há refeições registadas.")
            else:
                for m in meals:
                    print(
                        f"\nID: {m.get('id')}\n"
                        f"Utilizador ID: {m.get('user_id')}\n"
                        f"Alimento ID: {m.get('alimento_id')}\n"
                        f"Data: {m.get('data_registo')}\n"
                        f"Quantidade (g): {m.get('quantidade_gramas')}\n"
                        f"Tipo: {m.get('tipo_refeicao') or 'N/A'}\n"
                        + "-" * 50
                    )
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

    def view_meal(self):
        """
        Mostra os detalhes de uma refeição específica.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None
        
        """
        self._header("Ver refeição")
        try:
            meal_id = int(input("\nID da refeição: ").strip())
        except ValueError:
            print("\nErro: ID inválido.")
            return self._pausa()

        try:
            meal = self._db_get_meal_by_id(meal_id)
            if meal:
                print(
                    f"\nID: {meal.get('id')}\n"
                    f"Utilizador ID: {meal.get('user_id')}\n"
                    f"Alimento ID: {meal.get('alimento_id')}\n"
                    f"Data: {meal.get('data_registo')}\n"
                    f"Quantidade (g): {meal.get('quantidade_gramas')}\n"
                    f"Tipo: {meal.get('tipo_refeicao') or 'N/A'}"
                )
            else:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

#create meal

    def update_meal(self):
        """
        Atualiza os dados de uma refeição existente.

        :param self: Instância da classe MenuUser
        :type self: MenuUser
        :return: None
        :rtype: None
        
        """
        self._header("Actualizar refeição")
        try:
            meal_id = int(input("\nID da refeição: ").strip())
        except ValueError:
            print("\nErro: ID inválido.")
            return self._pausa()

        try:
            meal = self._db_get_meal_by_id(meal_id)
            if not meal:
                print(f"\nRefeição com ID {meal_id} não encontrada.")
                return self._pausa()

            print("\nDados actuais:")
            print(f"Alimento ID: {meal.get('alimento_id')}")
            print(f"Data: {meal.get('data_registo')}")
            print(f"Quantidade (g): {meal.get('quantidade_gramas')}")
            print(f"Tipo: {meal.get('tipo_refeicao') or 'N/A'}")
            print("\nDeixa em branco para manter o valor actual.")

            dados = {}
            v = input(f"\nNovo utilizador ID [{meal.get('user_id')}]: ").strip()
            if v:
                dados["user_id"] = int(v)
            v = input(f"Novo alimento ID [{meal.get('alimento_id')}]: ").strip()
            if v:
                dados["alimento_id"] = int(v)
            v = input(f"Nova data [{meal.get('data_registo')}]: ").strip()
            if v:
                dados["data_registo"] = v
            v = input(f"Nova quantidade [{meal.get('quantidade_gramas')}]: ").strip()
            if v:
                dados["quantidade_gramas"] = float(v)
            v = input(f"Novo tipo [{meal.get('tipo_refeicao') or 'N/A'}]: ").strip()
            if v:
                dados["tipo_refeicao"] = v

            if not dados:
                print("\nNenhuma alteração realizada.")
            else:
                ok = self._db_update_meal(meal_id, dados)
                print("\n✓ Refeição actualizada com sucesso!" if ok else "\nErro ao actualizar refeição.")
        except Exception as e:
            print(f"\nErro: {e}")
        self._pausa()

    #delete meal
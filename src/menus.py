import utils

def menu_deslogado():
    """
    Mostra o menu principal para utilizadores não autenticados.

<<<<<<< HEAD
=======

>>>>>>> origin/develop
    :return: Opção escolhida pelo utilizador.
    :rtype: str

    """
    utils.clear_screen()

    print("\n--- BEM-VINDO AO NUTRIAPP ---")
    print("1. Fazer Login")
    print("2. Registar Novo Utilizador")
    print("0. Sair")
    return input("Escolha uma opção: ").strip()


<<<<<<< HEAD
=======

>>>>>>> origin/develop
def menu_logado(username):
    """
    Mostra o menu principal para utilizadores autenticados.

<<<<<<< HEAD
=======

>>>>>>> origin/develop
    :param username: Nome do utilizador autenticado.
    :type username: str
    :return: Opção escolhida pelo utilizador.
    :rtype: str

    """
    utils.clear_screen()

    print(f"\n--- BEM-VINDO, {username} ---")
    print("1. Registar Refeição")
    print("2. Ver Diário")
    print("3. Editar Registo")
    print("4. Remover Registo")
    print("5. Gerir Alimentos")
    print("6. Ver/Editar Perfil")
    print("7. Ver IMC")
    print("0. Logout")
    return input("Escolha uma opção: ").strip()


<<<<<<< HEAD
=======

>>>>>>> origin/develop
def menu_admin(username):
    """
    Mostra o menu principal para utilizadores administradores.

<<<<<<< HEAD
=======

>>>>>>> origin/develop
    :param username: Nome do utilizador administrador.
    :type username: str
    :return: Opção escolhida pelo utilizador.
    :rtype: str

<<<<<<< HEAD
=======

>>>>>>> origin/develop
    """
    utils.clear_screen()

    print(f"\n--- ÁREA DE ADMINISTRADOR, {username} ---")
    print("1. Ver informações de um utilizador")
    print("2. Ver quantidade de utilizadores")
    print("3. Listar o nome de todos os utilizadores")
    print("4. Inserir Alimentos em lote")
    print("5. Apagar Alimentos em lote")
    print("6. Apagar Utilizador")
    print("7. Criar conta de administrador")
    print("0. Logout")
    return input("Escolha uma opção: ").strip()


def menu_editar_perfil(user_data):
    """
    Mostra o sub-menu para ver e editar o perfil do utilizador.
    (Lógica mantida aqui, pois é um loop de sub-menu)

    :param user_info: Dicionário com as informações do utilizador autenticado.
    :type user_info: dict
    :return: Dicionário atualizado com as informações do utilizador.
    :rtype: dict

    """
    user_id = user_info['user_id']

    while True:
        user_data = crud_login.get_UserById(user_id)
        if not user_data:
            print("Erro: Utilizador não encontrado.")
            break

    utils.clear_screen()

        print("\n--- 6. Ver/Editar Perfil ---")
        print(f"Username: {user_data['username']}")
        print(f"Peso: {user_data['peso_kg']} kg")
        print(f"Altura: {user_data['altura_cm']} cm")
        print(f"Objetivo: {user_data['objetivo_calorias']} kcal/dia")
        print("\nO que deseja fazer?")
        print("1. Editar Peso")
        print("2. Editar Altura")
        print("3. Editar Objetivo de Calorias")
        print("4. Editar Username")
        print("0. Voltar ao Menu Principal")

        choice = input("Escolha uma opção: ").strip()

        try:
            temp_user = User(
                username=user_data['username'],
                peso_kg=user_data['peso_kg'],
                altura_cm=user_data['altura_cm'],
                objetivo_calorias=user_data['objetivo_calorias']
            )

            novo_username = temp_user.username
            novo_peso = temp_user.peso_kg
            novo_altura = temp_user.altura_cm
            novo_objetivo = temp_user.objetivo_calorias

            match choice:
                case '1':
                    novo_peso = float(
                        input(f"Novo peso (actual: {novo_peso}): "))
                    temp_user.peso_kg = novo_peso
                case '2':
                    novo_altura = int(
                        input(f"Nova altura (actual: {novo_altura}): "))
                    temp_user.altura_cm = novo_altura
                case '3':
                    novo_objetivo = int(
                        input(f"Novo objectivo (actual: {novo_objetivo}): "))
                    temp_user.objetivo_calorias = novo_objetivo
                case '4':
                    novo_username = input(
                        f"Novo username (actual: {novo_username}): ").strip()
                    temp_user.username = novo_username
                case '0':
                    break
                case _:
                    print("Opção inválida.")
                    continue

            if choice in ['1', '2', '3', '4']:
                crud_login.update_user(
                    user_id, novo_username, novo_peso, novo_altura, novo_objetivo)
                print("Perfil actualizado com sucesso!")
                input("Pressione Enter para continuar...")

        except ValueError as e:
            print(f"Erro: Valor inválido - {e}")
            input("Pressione Enter para continuar...")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")
            input("Pressione Enter para continuar...")

    return crud_login.get_UserById(user_id)

    print("\n--- 6. Ver/Editar Perfil ---")
    print(f"Username: {user_data['username']}")
    print(f"Peso: {user_data['peso_kg']} kg")
    print(f"Altura: {user_data['altura_cm']} cm")
    print(f"Objetivo: {user_data['objetivo_calorias']} kcal/dia")
    print("\nO que deseja fazer?")
    print("1. Editar Peso")
    print("2. Editar Altura")
    print("3. Editar Objetivo de Calorias")
    print("4. Editar Username")
    print("5. Alterar palavra-passe")
    print("0. Voltar ao Menu Principal")

    return input("Escolha uma opção: ").strip()


def menu_gestao_alimentos():
    """
    Menu completo para Gerir Alimentos

    :return: A opçao escolhida
    :rtype: str

    """
    while True:
        print("\n--- 5. Gestão de Alimentos ---")
        print("1. Adicionar novo alimento (Create)")
        print("2. Listar todos os alimentos (Read)")
        print("3. Pesquisar alimento por nome (Read)")
        print("4. Atualizar um alimento (Update)")
        print("5. Apagar um alimento (Delete)")
        print("0. Voltar ao Menu Principal")

        choice = input("Escolha uma opção: ").strip()

        if choice == '1':
            print("\nAdicionar Novo Alimento:")
            try:
                nome = input("Nome do alimento: ")
                calorias = int(input("Calorias (por 100g): "))
                proteinas = float(input("Proteínas (por 100g): "))
                hidratos = float(input("Hidratos (por 100g): "))
                gorduras = float(input("Gorduras (por 100g): "))
                crud_alimentos.create_alimento(
                    nome, calorias, proteinas, hidratos, gorduras)
            except ValueError:
                print("Erro: Valores numéricos inválidos.")

        elif choice == '2':
            print("\nLista de Todos os Alimentos:")
            alimentos = crud_alimentos.get_all_alimentos()
            if not alimentos:
                print("Nenhum alimento na base de dados.")
            else:
                for alimento in alimentos:
                    print(f"ID {alimento['alimento_id']}: {alimento['nome']} "
                          f"({alimento['calorias']} kcal, P:{alimento['proteinas']}g, "
                          f"C:{alimento['hidratos']}g, G:{alimento['gorduras']}g)")

        elif choice == '3':
            print("\nPesquisar Alimento por Nome:")
            nome_pesquisa = input("Nome do alimento a pesquisar: ").strip()
            alimentos = crud_alimentos.get_alimento_by_nome(nome_pesquisa)
            if not alimentos:
                print("Nenhum alimento encontrado.")
            else:
                for alimento in alimentos:
                    print(f"ID {alimento['alimento_id']}: {alimento['nome']} "
                          f"({alimento['calorias']} kcal, P:{alimento['proteinas']}g, "
                          f"C:{alimento['hidratos']}g, G:{alimento['gorduras']}g)")

        elif choice == '4':
            print("\nAtualizar Alimento:")
            try:
                alimentos = crud_alimentos.get_all_alimentos()
                if not alimentos:
                    print("Nenhum alimento na base de dados.")
                    continue

                print("\nAlimentos disponíveis:")
                for alimento in alimentos:
                    print(f"ID {alimento['alimento_id']}: {alimento['nome']}")

                alimento_id_str = input(
                    "\nID do alimento a atualizar (0 para cancelar): ").strip()
                if alimento_id_str == '0':
                    continue

                alimento_id = int(alimento_id_str)

                alimento_atual = next(
                    (a for a in alimentos if a['alimento_id'] == alimento_id), None)

                if not alimento_atual:
                    print("Alimento não encontrado.")
                    continue

                print(f"\nAtualizando: {alimento_atual['nome']}")
                print("Deixe em branco para manter valor atual")

                nome = input(f"Nome [{alimento_atual['nome']}]: ").strip()
                nome = nome if nome else alimento_atual['nome']

                calorias_str = input(
                    f"Calorias [{alimento_atual['calorias']}]: ").strip()
                calorias = int(
                    calorias_str) if calorias_str else alimento_atual['calorias']

                proteinas_str = input(
                    f"Proteínas [{alimento_atual['proteinas']}]: ").strip()
                proteinas = float(
                    proteinas_str) if proteinas_str else alimento_atual['proteinas']

                hidratos_str = input(
                    f"Hidratos [{alimento_atual['hidratos']}]: ").strip()
                hidratos = float(
                    hidratos_str) if hidratos_str else alimento_atual['hidratos']

                gorduras_str = input(
                    f"Gorduras [{alimento_atual['gorduras']}]: ").strip()
                gorduras = float(
                    gorduras_str) if gorduras_str else alimento_atual['gorduras']

                crud_alimentos.update_alimento(
                    alimento_id, nome, calorias, proteinas, hidratos, gorduras)

            except ValueError:
                print("Erro: Valores numéricos inválidos.")

        elif choice == '5':
            print("\nApagar Alimento:")
            try:
                alimentos = crud_alimentos.get_all_alimentos()
                if not alimentos:
                    print("Nenhum alimento na base de dados.")
                    continue

                print("\nAlimentos disponíveis:")
                for alimento in alimentos:
                    print(f"ID {alimento['alimento_id']}: {alimento['nome']}")

                alimento_id_str = input(
                    "\nID do alimento a apagar (0 para cancelar): ").strip()
                if alimento_id_str == '0':
                    continue

                alimento_id = int(alimento_id_str)

                confirmacao = input("Tem a certeza? (s/N): ").strip().lower()
                if confirmacao == 's':
                    if crud_alimentos.delete_alimento(alimento_id):
                        print("Alimento apagado com sucesso!")
                    else:
                        print("Alimento não encontrado ou erro ao apagar.")
                else:
                    print("Operação cancelada.")

            except ValueError:
                print("Erro: ID deve ser um número.")

        elif choice == '0':
            return '0'

        else:
            print("Opção inválida.")

        input("\nPressione Enter para continuar...")

    print("\n--- 5. Gestão de Alimentos ---")
    print("1. Adicionar novo alimento")
    print("2. Listar todos os alimentos")
    print("3. Pesquisar alimento por nome")
    print("4. Atualizar um alimento")
    print("5. Apagar um alimento")
    print("0. Voltar ao Menu Principal")

    return input("Escolha uma opção: ").strip()

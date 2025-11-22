import database
import crud_login
import crud_alimentos
import crud_registos
import getpass
import utils
import logging_config
from admin import Admin
from user import User
from menus import menu_deslogado, menu_logado, menu_admin, menu_gestao_alimentos, menu_editar_perfil


def main():
    """
    Ponto de entrada do programa de gestão nutricional.

    Executa a inicialização da aplicação (configuração do logging, criação
    e povoamento das tabelas da base de dados e verificação/criação do
    utilizador admin por defeito) e, em seguida, inicia o loop interactivo
    principal onde o utilizador pode fazer login, registar-se e aceder aos
    menus da aplicação.

    :raises Exception: Se ocorrer um erro crítico durante a verificação/criação
        do admin (é tratado com logging e a função termina retornando)

    """
    logging_config.setup_logging()
    logger = logging_config.get_logger(__name__)
    logger.info("Sistema iniciado. A verificar tabelas e admin padrão.")
    database.create_tables()
    database.popular_base_dados()

    try:
        with database.get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = 'admin1'")
            if not cursor.fetchone():
                crud_login.create_admin_user("admin1", "123", 60, 170, 1000)
                logger.info("Admin padrão criado (username: admin1)")
    except Exception as e:
        print(f"Erro crítico ao verificar admin: {e}")
        logger.error(f"Falha crítica ao verificar admin: {e}")
        return

    user_logado = None
    user_obj = None

    while True:
        utils.clear_screen()

        if user_logado is None:
            choice = menu_deslogado()

            match choice:
                case "1":  # login
                    username = input("Username: ")
                    password = getpass.getpass("Password: ")

                    user_logado = crud_login.login(username, password)

                    if not user_logado:
                        print("Login falhou. Tente novamente.")
                        logger.warning(
                            f"Login falhado para o username: {username}")
                        input("\nLogin falhou. Pressione Enter para tentar novamente...") 
                        continue

                    try:
                        user_logado = dict(user_logado)
                        user_obj = User(
                            username=user_logado["username"],
                            peso_kg=user_logado.get("peso_kg"),
                            altura_cm=user_logado.get("altura_cm"),
                            objetivo_calorias=user_logado.get(
                                "objetivo_calorias"),
                        )
                        logger.info(
                            f"Login sucesso. UserID: {user_logado['user_id']}, Username: {username}")
                    except Exception as e:
                        print(f"Erro ao carregar perfil de utilizador: {e}")
                        logger.error(
                            f"Erro ao carregar perfil. UserID: {user_logado['user_id']}. Erro: {e}")
                        user_logado = None

                case '2':  # Registo de utilizador
                    print("\n--- Novo Registo de Utilizador ---")
                    username = input("Username*: ").strip()
                    password = getpass.getpass("Password*: ")

                    if not username:
                        print("Erro: Username é obrigatório.")
                        continue
                    if len(password) < 3:
                        print("Erro: Password deve ter pelo menos 3 caracteres.")
                        continue

                    try:
                        peso_kg = float(input("Qual o seu peso (kg)? "))
                        altura_cm = int(input("Qual a sua altura em cm? "))
                        objetivo_calorias = int(
                            input("Qual o seu objetivo de calorias diárias? "))

                        temp_user = User(
                            username="temp_valid",
                            peso_kg=peso_kg,
                            altura_cm=altura_cm,
                            objetivo_calorias=objetivo_calorias
                        )

                        user_id = crud_login.create_user(
                            username, password, peso_kg, altura_cm, objetivo_calorias)

                        if user_id:
                            print(
                                f"Utilizador '{username}' registado com sucesso! Por favor, faça login.")
                            logger.info(
                                f"Novo utilizador registado. UserID: {user_id}, Username: {username}")

                    except ValueError as e:
                        print(f"\nErro no registo: {e}\n")
                    except Exception as e:
                        print(f"\nErro inesperado: {e}\n")

                case '0':  # LogOff
                    logger.info("Sistema desligado")
                    print("Até à próxima!")
                    break

                case _:
                    print("Opção inválida. Tente novamente.")

        else:
            role = user_logado.get("role")
            is_admin = (str(role).lower() == "admin")
            user_id_logado = user_logado['user_id']
            username_logado = user_logado['username']

            if is_admin:
                choice = menu_admin(username_logado)
                log_detalhes = f"Escolha: {choice}"

                match choice:
                    case '0':
                        logger.info(
                            f"Logout. UserID: {user_id_logado}. Detalhes: {log_detalhes}")
                        user_obj = None
                    case '1':
                        username_pesq = input(
                            "Quer ver as informações de que utilizador: ")
                        Admin.pesquisar_user(username_pesq)
                        log_detalhes = f"Pesquisou user: {username_pesq}"
                    case '2':
                        Admin.nr_utilizadores()
                        log_detalhes = "Viu nr. utilizadores"
                    case '3':
                        Admin.listar_utilizadores()
                        log_detalhes = "Listou utilizadores"
                    case '4':
                        Admin.inserir_em_lote()
                        log_detalhes = "Inseriu alimentos em lote"
                    case '5':
                        Admin.apagar_em_lote()
                        log_detalhes = "Apagou alimentos em lote"
                    case '6':
                        Admin.apagar_user()
                        log_detalhes = "Apagou utilizador"
                    case '7':
                        Admin.criar_admin()
                        log_detalhes = "Criou novo admin"
                    case _:
                        print("Opção inválida. Tente novamente.")

                logger.info(
                    f"Menu Admin. UserID: {user_id_logado}. Detalhes: {log_detalhes}")
                if choice != '0':
                    input("Pressione Enter para continuar...")

            else:
                choice = menu_logado(username_logado)
                log_detalhes = f"Escolha: {choice}"

                match choice:
                    case '0':
                        logger.info(
                            f"Logout. UserID: {user_id_logado}. Detalhes: {log_detalhes}")
                        user_logado = None
                        user_obj = None

                    case '1':  # Registar Refeição
                        print("\n--- 1. Registar Refeição ---")

                        tipo_refeicao = input(
                            "Tipo de refeição (ex: Almoço, Jantar): ").strip()
                        if not tipo_refeicao:
                            tipo_refeicao = "N/A"

                        alimentos = crud_alimentos.get_all_alimentos()
                        if not alimentos:
                            print(
                                "Nenhum alimento na base de dados. Adicione no menu 'Gerir Alimentos'.")
                            continue

                        print("\nAlimentos Disponíveis:")
                        for alimento in alimentos:
                            print(
                                f"  ID {alimento['alimento_id']}: {alimento['nome']}")

                        while True:
                            print(
                                f"\n--- Adicionar alimento ao '{tipo_refeicao}' ---")
                            try:
                                alimento_id_str = input(
                                    "ID do alimento (0 para terminar refeição): ").strip()
                                if alimento_id_str == '0':
                                    break

                                alimento_id = int(alimento_id_str)

                                if alimento_id == 0:
                                    print("Operação cancelada.")
                                else:
                                    if not next((a for a in alimentos if a['alimento_id'] == alimento_id), None):
                                        print("Erro: ID do alimento não existe.")
                                        continue

                                    quantidade = float(
                                        input("Quantidade (em gramas): "))
                                    if quantidade <= 0:
                                        print(
                                            "Erro: Quantidade deve ser positiva.")
                                        continue

                                    crud_registos.create_registo(
                                        user_id_logado, alimento_id, quantidade, tipo_refeicao)
                                    print(f"Adicionado ao {tipo_refeicao}!")

                            except ValueError:
                                print("Erro: ID e quantidade devem ser números.")
                            except Exception as e:
                                print(f"Ocorreu um erro: {e}")

                        print(f"\nRefeição '{tipo_refeicao}' finalizada!")
                        log_detalhes = f"Registou refeição: {tipo_refeicao}"

                    case '2':  # Diário de refeições
                        print("\n--- 2. Ver Diário ---")
                        data_filtro = input(
                            "Ver que dia? (AAAA-MM-DD, deixe em branco para ver todos; 0 para cancelar): ").strip()

                        if data_filtro == "0":
                            print("Operação cancelada.")
                        else:
                            registos = crud_registos.get_registos_by_user(
                                user_id_logado, data_filtro or None)
                            filtro_label = data_filtro or "todos"
                            log_detalhes = f"Viu diário (filtro: {filtro_label})"

                            if not registos:
                                print("Nenhum registo encontrado.")
                            else:
                                grand_total_cal = 0
                                grand_total_prot = 0
                                refeicoes_agrupadas = {}

                                for reg in registos:
                                    data_limpa = reg['data_registo'].split('T')[0]
                                    chave = f"{data_limpa} | {reg['tipo_refeicao']}"

                                    if chave not in refeicoes_agrupadas:
                                        refeicoes_agrupadas[chave] = []
                                    refeicoes_agrupadas[chave].append(reg)

                                for refeicao_titulo, lista_items in refeicoes_agrupadas.items():
                                    print(f"\nREFEIÇÃO: {refeicao_titulo}")
                                    subtotal_cal = 0
                                    subtotal_prot = 0

                                    for reg in lista_items:
                                        print(
                                            f"- ID {reg['registo_id']}: {reg['alimento_nome']} ({reg['quantidade_gramas']}g) -> {reg['calorias_total']:.1f} kcal")

                                        subtotal_cal += reg['calorias_total']
                                        subtotal_prot += reg['proteinas_total']

                                    grand_total_cal += subtotal_cal
                                    grand_total_prot += subtotal_prot

                                    print(
                                        f"Subtotal Refeição: {subtotal_cal:.1f} kcal | {subtotal_prot:.1f}g Proteína")

                                print("\n" + "="*30)
                                print(
                                    f"TOTAL GERAL: {grand_total_cal:.1f} kcal | {grand_total_prot:.1f}g Proteína")

                    case '3':  # Editar Registo
                        print("\n--- 3. Editar Registo ---")
                        registos = crud_registos.get_registos_by_user(
                            user_id_logado)

                        if not registos:
                            print("Não tens registos para editar.")
                            input("\nPressione Enter para continuar...")
                            continue

                        refeicoes_agrupadas = {}
                        for reg in registos:
                            data_limpa = reg['data_registo'].split('T')[0]
                            chave = f"{data_limpa} | {reg['tipo_refeicao']}"
                            if chave not in refeicoes_agrupadas:
                                refeicoes_agrupadas[chave] = []
                            refeicoes_agrupadas[chave].append(reg)

                        for refeicao_titulo, lista_items in refeicoes_agrupadas.items():
                            print(f"--- {refeicao_titulo} ---")
                            for reg in lista_items:
                                print(
                                    f"  [ID: {reg['registo_id']}] {reg['alimento_nome']} ({reg['quantidade_gramas']}g)")

                        print("----------------------------")

                        try:
                            registo_id = int(
                                input("ID do registo a editar (0 para cancelar): "))
                            if registo_id == 0:
                                continue

                            nova_quantidade = float(
                                input("Nova quantidade (em gramas): "))
                            novo_tipo = input(
                                "Novo tipo de refeição: ").strip()
                            if not novo_tipo:
                                novo_tipo = "N/A"

                            if nova_quantidade <= 0:
                                print("Erro: Quantidade deve ser positiva.")
                                continue

                            crud_registos.update_registo(
                                registo_id, user_id_logado, nova_quantidade, novo_tipo)
                            log_detalhes = f"Editou registo: {registo_id}"

                        except ValueError:
                            print("Erro: ID e quantidade devem ser números.")

                    case '4':  # Remover Registo
                        print("\n--- 4. Remover Registo ---")

                        registos = crud_registos.get_registos_by_user(
                            user_id_logado)

                        if not registos:
                            print("Não tens registos para apagar.")
                            input("\nPressione Enter para continuar...")
                            continue

                        print("O teu histórico recente:")
                        refeicoes_agrupadas = {}
                        for reg in registos:
                            data_limpa = reg['data_registo'].split('T')[0]
                            chave = f"{data_limpa} | {reg['tipo_refeicao']}"
                            if chave not in refeicoes_agrupadas:
                                refeicoes_agrupadas[chave] = []
                            refeicoes_agrupadas[chave].append(reg)

                        for refeicao_titulo, lista_items in refeicoes_agrupadas.items():
                            print(f"--- {refeicao_titulo} ---")
                            for reg in lista_items:
                                print(
                                    f"  [ID: {reg['registo_id']}] {reg['alimento_nome']} ({reg['quantidade_gramas']}g)")

                        print("----------------------------")

                        try:
                            registo_id = int(
                                input("ID do registo a apagar (0 para cancelar): "))
                            if registo_id == 0:
                                continue

                            confirmacao = input(
                                "Tem a certeza? (s/N): ").strip().lower()
                            if confirmacao == 's':
                                crud_registos.delete_registo(
                                    registo_id, user_id_logado)
                                log_detalhes = f"Apagou registo: {registo_id}"
                            else:
                                print("Operação cancelada.")

                        except ValueError:
                            print("Erro: ID deve ser um número.")

                    case '5':  # Gerir Alimentos
                        log_detalhes = "Entrou menu gestão alimentos"
                        logger.info(
                            f"Menu User. UserID: {user_id_logado}. Detalhes: {log_detalhes}")

                        while True:
                            utils.clear_screen()
                            choice_alimentos = menu_gestao_alimentos()

                            if choice_alimentos == '1':
                                print("\nAdicionar Novo Alimento:")
                                try:
                                    nome = input("Nome do alimento: ")
                                    calorias = int(
                                        input("Calorias (por 100g): "))
                                    proteinas = float(
                                        input("Proteínas (por 100g): "))
                                    hidratos = float(
                                        input("Hidratos (por 100g): "))
                                    gorduras = float(
                                        input("Gorduras (por 100g): "))
                                    crud_alimentos.create_alimento(
                                        nome, calorias, proteinas, hidratos, gorduras)
                                except ValueError:
                                    print("Erro: Valores numéricos inválidos.")

                            elif choice_alimentos == '2':
                                print("\nLista de Todos os Alimentos:")
                                alimentos = crud_alimentos.get_all_alimentos()
                                if not alimentos:
                                    print("Nenhum alimento na base de dados.")
                                else:
                                    for alimento in alimentos:
                                        print(f"ID {alimento['alimento_id']}: {alimento['nome']} "
                                              f"({alimento['calorias']} kcal, P:{alimento['proteinas']}g, "
                                              f"C:{alimento['hidratos']}g, G:{alimento['gorduras']}g)")

                            elif choice_alimentos == '3':
                                print("\nPesquisar Alimento por Nome:")
                                nome_pesquisa = input(
                                    "Nome do alimento a pesquisar: ").strip()
                                alimentos = crud_alimentos.get_alimento_by_nome(
                                    nome_pesquisa)
                                if not alimentos:
                                    print("Nenhum alimento encontrado.")
                                else:
                                    for alimento in alimentos:
                                        print(f"ID {alimento['alimento_id']}: {alimento['nome']} "
                                              f"({alimento['calorias']} kcal, P:{alimento['proteinas']}g, "
                                              f"C:{alimento['hidratos']}g, G:{alimento['gorduras']}g)")

                            elif choice_alimentos == '4':
                                print("\nAtualizar Alimento:")
                                try:
                                    alimentos = crud_alimentos.get_all_alimentos()
                                    if not alimentos:
                                        print(
                                            "Nenhum alimento na base de dados.")
                                        continue

                                    print("\nAlimentos disponíveis:")
                                    for alimento in alimentos:
                                        print(
                                            f"ID {alimento['alimento_id']}: {alimento['nome']}")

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

                                    print(
                                        f"\nAtualizando: {alimento_atual['nome']}")
                                    print(
                                        "Deixe em branco para manter valor atual")

                                    nome = input(
                                        f"Nome [{alimento_atual['nome']}]: ").strip()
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

                            elif choice_alimentos == '5':
                                print("\nApagar Alimento:")
                                try:
                                    alimentos = crud_alimentos.get_all_alimentos()
                                    if not alimentos:
                                        print(
                                            "Nenhum alimento na base de dados.")
                                        continue

                                    print("\nAlimentos disponíveis:")
                                    for alimento in alimentos:
                                        print(
                                            f"ID {alimento['alimento_id']}: {alimento['nome']}")

                                    alimento_id_str = input(
                                        "\nID do alimento a apagar (0 para cancelar): ").strip()
                                    if alimento_id_str == '0':
                                        continue

                                    alimento_id = int(alimento_id_str)

                                    confirmacao = input(
                                        "Tem a certeza? (s/N): ").strip().lower()
                                    if confirmacao == 's':
                                        if crud_alimentos.delete_alimento(alimento_id):
                                            print(
                                                "Alimento apagado com sucesso!")
                                        else:
                                            print(
                                                "Alimento não encontrado ou erro ao apagar.")
                                    else:
                                        print("Operação cancelada.")

                                except ValueError:
                                    print("Erro: ID deve ser um número.")

                            elif choice_alimentos == '0':
                                break

                            else:
                                print("Opção inválida.")

                            if choice_alimentos != '0':
                                input("\nPressione Enter para continuar...")

                    case '6':  # Ver/Editar Perfil
                        log_detalhes = "Entrou no menu de perfil"
                        logger.info(
                            f"Menu User. UserID: {user_id_logado}. Detalhes: {log_detalhes}")

                        while True:
                            dados_atuais = crud_login.get_UserById(
                                user_id_logado)
                            if not dados_atuais:
                                print("Erro: Utilizador não encontrado.")
                                break

                            choice_perfil = menu_editar_perfil(dados_atuais)

                            if choice_perfil == '0':
                                break

                            elif choice_perfil == '5':
                                print("\n--- Alterar Palavra-passe ---")
                                crud_login.recover_password(
                                    dados_atuais['username'])
                                input("Pressione Enter para continuar...")
                                continue

                            elif choice_perfil in ['1', '2', '3', '4']:
                                try:
                                    temp_user = User(
                                        username=dados_atuais['username'],
                                        peso_kg=dados_atuais['peso_kg'],
                                        altura_cm=dados_atuais['altura_cm'],
                                        objetivo_calorias=dados_atuais['objetivo_calorias']
                                    )

                                    novo_username = temp_user.username
                                    novo_peso = temp_user.peso_kg
                                    novo_altura = temp_user.altura_cm
                                    novo_objetivo = temp_user.objetivo_calorias

                                    match choice_perfil:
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

                                    crud_login.update_user(
                                        user_id_logado, novo_username, novo_peso, novo_altura, novo_objetivo)
                                    print("Perfil actualizado com sucesso!")

                                    if choice_perfil == '4':
                                        username_logado = novo_username

                                except ValueError as e:
                                    print(f"Erro: Valor inválido - {e}")
                                except Exception as e:
                                    print(f"Ocorreu um erro: {e}")

                                input("Pressione Enter para continuar...")

                            else:
                                print("Opção inválida.")
                                input("Pressione Enter para continuar...")

                        # Atualizar objeto de sessão
                        user_logado = dict(
                            crud_login.get_UserById(user_id_logado))
                        user_obj = User(
                            username=user_logado["username"],
                            peso_kg=user_logado.get("peso_kg"),
                            altura_cm=user_logado.get("altura_cm"),
                            objetivo_calorias=user_logado.get(
                                "objetivo_calorias"),
                        )
                        log_detalhes = "Editou perfil"

                    case '7':  # Ver IMC
                        if user_obj and user_obj.peso_kg is not None and user_obj.altura_cm is not None:
                            print(
                                f"\nO seu IMC é: {user_obj.imc} ({user_obj.categoria_imc()})")
                        else:
                            print(
                                "\nDados de peso/altura em falta. Edite o seu perfil (Opção 6).")
                        log_detalhes = "Viu IMC"

                    case _:
                        print("Opção inválida. Tente novamente.")

                logger.info(
                    f"Menu User. UserID: {user_id_logado}. Detalhes: {log_detalhes}")
                if user_logado and choice != '0':
                    input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
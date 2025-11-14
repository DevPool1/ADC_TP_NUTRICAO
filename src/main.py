import database
import crud_login
import crud_alimentos
import crud_registos
import getpass
import menuUser

def menu_deslogado():
    """
    Mostra o menu para utilizadores que ainda não fizeram login.
    
    :return: None
    :rtype: None

    """
    print("\n--- BEM-VINDO AO NUTRIAPP ---")
    print("1. Fazer Login")
    print("2. Registar Novo Utilizador")
    print("0. Sair")

def menu_logado(username):
    """
    Mostra o menu para utilizadores que já fizeram login.
    
    :param username: Nome do utilizador que fez login
    :type username: str
    :return: None
    :rtype: None

    """
    print(f"\n--- BEM-VINDO, {username} ---")
    print("1. Registar Refeição (Create)")
    print("2. Ver Diário (Read)")
    print("3. Editar Registo (Update)")
    print("4. Remover Registo (Delete)")
    print("5. Gerir Alimentos (Sub-menu)")
    print("6. Ver/Editar Perfil")
    
    print("7. gerir Refeições")
    print("8. Alterar palavra passe")
    print("0. Logout")

def menu_gestao_alimentos():

    """
    Mostra o sub-menu para gerir alimentos (CRUD).
    
    :return: None
    :rtype: None

    """
    while True:
        print("\n--- 5. Gestão de Alimentos ---")
        print("1. Adicionar novo alimento (Create)")
        print("2. Listar todos os alimentos (Read)")
        print("3. Pesquisar alimento por nome (Read)")
        print("4. Atualizar um alimento (Update)")
        print("5. Apagar um alimento (Delete)")
        print("0. Voltar ao Menu Principal")
        
        choice = input("Escolha uma opção: ")

        if choice == '1':
            print("\nAdicionar Novo Alimento:")
            try:
                nome = input("Nome do alimento: ")
                calorias = int(input("Calorias (por 100g): "))
                proteinas = float(input("Proteínas (por 100g): "))
                hidratos = float(input("Hidratos (por 100g): "))
                gorduras = float(input("Gorduras (por 100g): "))
                crud_alimentos.create_alimento(nome, calorias, proteinas, hidratos, gorduras)
            except ValueError:
                print("Erro: Valores numéricos inválidos.")
        
        elif choice == '2':
            print("\nLista de Todos os Alimentos:")
            alimentos = crud_alimentos.get_all_alimentos()
            if not alimentos:
                print("Nenhum alimento na base de dados.")
            for alimento in alimentos:
                print(f"ID {alimento['alimento_id']}: {alimento['nome']} ({alimento['calorias']} kcal)")
    
        elif choice == '0':
            break
        
        else:
            print("Opção inválida.")
        
        input("\nPressione Enter para continuar...")

def menu_editar_perfil(user_info):
    """
    Mostra o sub-menu para ver e editar o perfil do utilizador.

    :param user_info: Dicionário com as informações do utilizador
    :type user_info: tuple
    :return: None
    :rtype: None

    """
    user_id = user_info['user_id']
    username = user_info['username']

    user_data = crud_login.get_UserById(user_id) 

    while True:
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

        choice = input("Escolha uma opção: ")

        try:
            novo_username = user_data['username']
            novo_peso = user_data['peso_kg']
            novo_altura = user_data['altura_cm']
            novo_objetivo = user_data['objetivo_calorias']

            if choice == '1':
                novo_peso = float(input(f"Novo peso (atual: {novo_peso}): "))
            elif choice == '2':
                novo_altura = int(input(f"Nova altura (atual: {novo_altura}): "))
            elif choice == '3':
                novo_objetivo = int(input(f"Novo objetivo (atual: {novo_objetivo}): "))
            elif choice == '4':
                novo_username = input(f"Novo username (atual: {novo_username}): ")
            elif choice == '0':
                break  # Sai do sub-menu
            else:
                print("Opção inválida.")
                continue  # Volta ao início do 'while'

            # Se não foi '0' ou 'inválido', tenta atualizar
            if choice in ['1', '2', '3', '4']:
                crud_login.update_user(user_id, novo_username, novo_peso, novo_altura, novo_objetivo)
                print("Perfil atualizado com sucesso!")
                # Recarrega os dados para mostrar na próxima iteração
                user_data = crud_login.get_UserById(user_id)
                input("Pressione Enter para continuar...")

        except ValueError:
            print("Erro: Valor numérico inválido.")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

def _run_menu_user_cli():
    """
    Executa o menu externo (menuUser.MenuUser ou menuUser.menuUser) sem remover nada do fluxo atual.
    
    :return: None
    :rtype: None
    """
    # Detecta a classe quer esteja nomeada 'MenuUser' quer 'menuUser'
    MenuCls = getattr(menuUser, 'MenuUser', None) or getattr(menuUser, 'menuUser', None)
    if MenuCls is None:
        print("Não foi possível encontrar a classe 'MenuUser' ou 'menuUser' no módulo 'menuUser'.")
        return

    menu = MenuCls()
    try:
        menu.run()
    except KeyboardInterrupt:
        print("\nSaindo...")
    except Exception as e:
        print(f"\nErro inesperado: {e}")

def main():
    """
    Método principal que executa o programa.

    :return: None
    :rtype: None
    """
    database.create_tables() 
    database.popular_base_dados()
    user_logado = None 

    while True:
        if user_logado is None:
            menu_deslogado()
            choice = input("Escolha uma opção: ")

            if choice == '1':
                username = input("Username: ")
                password = getpass.getpass("Password: ")
                user_logado = crud_login.login(username, password)
            
            elif choice == '2':
                print("\n--- Novo Registo de Utilizador ---")
                username = input("Username*: ")
                password = input("Password*: ")
                
                try:
                    peso_kg = float(input("Qual o seu peso (ex: 70.5)? "))
                    altura_cm = int(input("Qual a sua altura em cm (ex: 175)? "))
                    objetivo_calorias = int(input("Qual o seu objetivo de calorias diarias? "))
                except ValueError:
                    print("Erro: Peso, altura e calorias devem ser números.")
                    continue 

                user_id = crud_login.create_user(username, password, peso_kg, altura_cm, objetivo_calorias)
                
                if user_id:
                    print(f"Utilizador '{username}' registado com sucesso! Por favor, faça login.")
            
            elif choice == '0':
                print("Até à próxima!")
                break 
            
            else:
                print("Opção inválida. Tente novamente.")

        else:
            menu_logado(user_logado['username']) 
            choice = input("Escolha uma opção: ")
            user_id_logado = user_logado['user_id']  # Guarda o ID para o passarmos às funções

            if choice == '0':
                print(f"Até à próxima, {user_logado['username']}!")
                user_logado = None
            
            elif choice == '1':
                
                print("\n--- 1. Registar Refeição ---")
                try:
                    print("Lista de Alimentos Disponíveis: ")
                    print("Digite 0 para cancelar")
                    
                    alimentos = crud_alimentos.get_all_alimentos()
                    for alimento in alimentos:
                        print(f"  ID {alimento['alimento_id']}: {alimento['nome']}")
                
                    alimento_id = int(input("ID do alimento que consumiu:(0 para cancelar) "))
                    
                    if alimento_id == 0:
                        menu_logado(user_logado['username'])
                        
                    
                    else:
                        quantidade = float(input("Quantidade (em gramas): "))
                        tipo_refeicao = input("Tipo de refeição (ex: Pequeno-almoço): ")
                        crud_registos.create_registo(user_id_logado, alimento_id, quantidade, tipo_refeicao)
                
                      
                
                except ValueError:
                    print("Erro: ID e quantidade devem ser números.")
                except Exception as e:
                    print(f"Ocorreu um erro: {e}")
                input("Pressione Enter para continuar...")

            elif choice == '2':
                print("\n--- 2. Ver Diário ---")
                data_filtro = input("Ver que dia? (AAAA-MM-DD, deixe em branco para ver todos): ")
                #TODO adicionei a opção de cancelar talvez tem maneira melhor de fazer
                print("Digite 0 para cancelar")
                if data_filtro == "0":
                    menu_logado(user_logado['username'])
                else:
                    registos = crud_registos.get_registos_by_user(user_id_logado, data_filtro or None)
                    
                    if not registos:
                        
                        print("Nenhum registo encontrado.")
                    else:
                        total_cal = 0
                        total_prot = 0
                        for reg in registos:
                            print(f"\nID Registo: {reg['registo_id']} ({reg['tipo_refeicao']})")
                            print(f"  Data: {reg['data_registo']}")
                            print(f"  Alimento: {reg['alimento_nome']} ({reg['quantidade_gramas']}g)")
                            print(f"  Calorias: {reg['calorias_total']:.1f} kcal")
                            total_cal += reg['calorias_total']
                            total_prot += reg['proteinas_total']
                        
                        print("-" * 20)
                        print(f"TOTAL: {total_cal:.1f} kcal | {total_prot:.1f}g Proteína")
                    
                    input("Pressione Enter para continuar...")

            elif choice == '3':
                #TODO aqui falta adicionar opção cancelar
                print("\n--- 3. Editar Registo ---")
                try:
                    registo_id = int(input("ID do registo que deseja editar: "))
                    nova_quantidade = float(input("Nova quantidade (em gramas): "))
                    novo_tipo = input("Novo tipo de refeição: ")
                    
                    crud_registos.update_registo(registo_id, user_id_logado, nova_quantidade, novo_tipo)
                except ValueError:
                    print("Erro: ID e quantidade devem ser números.")
                input("Pressione Enter para continuar...")

            elif choice == '4':
                print("\n--- 4. Remover Registo ---")
                try:
                    registo_id = int(input("ID do registo que deseja apagar: "))
                    crud_registos.delete_registo(registo_id, user_id_logado)
                except ValueError:
                    print("Erro: ID deve ser um número.")
                input("Pressione Enter para continuar...")

            elif choice == '5':
                menu_gestao_alimentos()

            elif choice == '6':
                menu_editar_perfil(user_logado)
                user_logado = crud_login.get_UserById(user_logado['user_id'])

            elif choice == '7':
                try:
                    menuUser.MenuUser().run()
                except KeyboardInterrupt:
                    print("\nSaindo...")
                except Exception as e:
                    print(f"\nErro inesperado: {e}")
                input("Pressione Enter para continuar...")
            
            elif choice == '8':
                crud_login.recover_password(user_logado['username'])
                user_logado = None  
                
            else:
                print("Opção inválida. Tente novamente.")
                user_logado = crud_login.get_UserById(user_logado['user_id']) 

            
                            
if __name__ == "__main__":
    main()
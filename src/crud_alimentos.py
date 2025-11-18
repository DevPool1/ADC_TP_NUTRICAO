import sqlite3
from database import get_db_connection


def create_alimento(nome, calorias, proteinas, hidratos, gorduras):
    """
    Adiciona um novo alimento à base de dados.
    Verifica se o nome já existe.

    :param nome: Nome do alimento a ser adicionado.
    :type nome: str
    :param calorias: Calorias do alimento a ser adicionado.
    :type calorias: int
    :param proteinas: Proteínas do alimento a ser adicionado.
    :type proteinas: float
    :param hidratos: Hidratos de carbono do alimento a ser adicionado.
    :type hidratos: float
    :param gorduras: Gorduras do alimento a ser adicionado.
    :type gorduras: float
    :return: ID do alimento criado ou None caso já exista ou ocorra erro.
    :rtype: int ou None

    :raises sqlite3.IntegrityError: Se o nome do alimento já existir na base de dados.

    """
    if not nome or not nome.strip():
        print("Erro: O nome do alimento não pode estar vazio.")
        return None

    if calorias < 0 or proteinas < 0 or hidratos < 0 or gorduras < 0:
        print("Erro: Valores nutricionais não podem ser negativos.")
        return None

    sql = """INSERT INTO alimentos (nome, calorias, proteinas, hidratos, gorduras)
             VALUES (?, ?, ?, ?, ?)"""

    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome.strip(), calorias,
                           proteinas, hidratos, gorduras))
            conn.commit()
            print(f"Alimento '{nome}' criado com sucesso!")
            return cursor.lastrowid
    except sqlite3.IntegrityError:
        print(f"Erro: O alimento '{nome}' já existe na base de dados.")
        return None
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return None


def get_all_alimentos():
    """Retorna todos os alimentos da base de dados, ordenados por nome.

    :return: Lista com todos os alimentos, onde cada alimento é representado por um tuplo.
    :rtype: list[tuple]

    :raises sqlite3.DatabaseError: Se ocorrer um erro ao aceder à base de dados.

    """
    sql = "SELECT * FROM alimentos ORDER BY nome"
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql)
        return cursor.fetchall()


def get_alimento_by_nome(nome):
    """Pesquisa alimentos cujo nome contenha o texto_pesquisa.

    :param nome: Nome do elemento que queremos pesquisar.
    :type nome: str
    :return: Lista de alimentos que correspondem ao critério de pesquisa.
    :rtype: list[tuple]

    :raises sqlite3.DatabaseError: Se ocorrer um erro ao aceder à base de dados.

    """
    sql = "SELECT * FROM alimentos WHERE nome LIKE ? ORDER BY nome"
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, (f'%{nome}%',))
        return cursor.fetchall()


def update_alimento(alimento_id, nome, calorias, proteinas, hidratos, gorduras):
    """Atualiza um alimento existente pelo seu ID.

    :param alimento_id: ID do alimento a ser atualizado.
    :type alimento_id: int
    :param nome: Novo nome do alimento.
    :type nome: str
    :param calorias: Novas calorias do alimento.
    :type calorias: int
    :param proteinas: Novas proteínas do alimento.
    :type proteinas: float
    :param hidratos: Novos hidratos de carbono do alimento.
    :type hidratos: float
    :param gorduras: Novas gorduras do alimento.
    :type gorduras: float
    :return: True se o alimento foi atualizado com sucesso, False caso contrário.
    :rtype: bool

    :raises sqlite3.DatabaseError: Se ocorrer um erro ao aceder à base de dados.

    """
    sql = """UPDATE alimentos 
             SET nome = ?, calorias = ?, proteinas = ?, hidratos = ?, gorduras = ?
             WHERE alimento_id = ?"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome.strip(), calorias,
                           proteinas, hidratos, gorduras, alimento_id))
            conn.commit()
            if cursor.rowcount > 0:
                print(f"Alimento '{nome}' atualizado com sucesso!")
                return True
            else:
                print("Erro: Alimento não encontrado.")
                return False
    except sqlite3.IntegrityError:
        print(f"Erro: Já existe um alimento com o nome '{nome}'.")
        return False
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return False


def delete_alimento(alimento_id):
    """Apaga um alimento pelo seu ID.

    :param alimento_id: ID do alimento a ser apagado.
    :type alimento_id: int
    :return: True se o alimento foi apagado com sucesso, False caso contrário.
    :rtype: bool

    :raises sqlite3.DatabaseError: Se ocorrer um erro ao aceder à base de dados.

    """
    sql = "DELETE FROM alimentos WHERE alimento_id = ?"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (alimento_id,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Erro de base de dados: {e}")
        return False

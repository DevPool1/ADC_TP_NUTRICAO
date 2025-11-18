import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'nutricao.db')
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')


def get_db_connection():
    """
    Estabelece e retorna uma conexão à base de dados SQLite.

    :return: Conexão à base de dados
    :rtype: sqlite3.Connection
    """
    os.makedirs(DATA_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

<<<<<<< HEAD

def popular_base_dados():
    """Popula a base de dados com alguns alimentos iniciais, se estiver vazia.

=======

def popular_base_dados():
    """
    Popula a base de dados com alguns alimentos iniciais, se estiver vazia.

>>>>>>> origin/develop
    """
    try:
        import crud_alimentos
    except ImportError:
        print("Erro: Não foi possível importar crud_alimentos para popular a BD.")
        return

    alimentos = crud_alimentos.get_all_alimentos()

    if not alimentos:
        print("A popular a base de dados com alimentos iniciais...")
        try:
            crud_alimentos.create_alimento("Maçã", 52, 0.3, 14, 0.2)
            crud_alimentos.create_alimento(
                "Peito de Frango (grelhado)", 165, 31, 0, 3.6)
            crud_alimentos.create_alimento(
                "Arroz Branco (cozido)", 130, 2.7, 28, 0.3)
            crud_alimentos.create_alimento("Ovo (cozido)", 155, 13, 1.1, 11)
            print("Base de dados populada com 4 alimentos.")
        except Exception as e:
            print(f"Erro ao popular a base de dados: {e}")


def create_tables():
    """
    Cria as tabelas necessárias na base de dados, se não existirem.

    """
<<<<<<< HEAD
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                peso_kg REAL,
                altura_cm INTEGER,
                objetivo_calorias INTEGER,
                role TEXT NOT NULL DEFAULT 'user'
            );
            """)
=======
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        peso_kg REAL,
        altura_cm INTEGER,
        objetivo_calorias INTEGER,
        role TEXT NOT NULL DEFAULT 'user'
    );
    """)
>>>>>>> origin/develop

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS alimentos (
                alimento_id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT UNIQUE NOT NULL,
                calorias INTEGER NOT NULL,
                proteinas REAL NOT NULL,
                hidratos REAL NOT NULL,
                gorduras REAL NOT NULL
            );
            """)

<<<<<<< HEAD
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS registos_diarios (
                registo_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                alimento_id INTEGER NOT NULL,
                data_registo TEXT NOT NULL,
                quantidade_gramas REAL NOT NULL,
                tipo_refeicao TEXT,
                FOREIGN KEY (user_id) REFERENCES users (user_id),
                FOREIGN KEY (alimento_id) REFERENCES alimentos (alimento_id)
            );
            """)

    except sqlite3.Error as e:
        print(f"Erro ao criar as tabelas :{e}")
=======
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registos_diarios (
        registo_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        alimento_id INTEGER NOT NULL,
        data_registo TEXT NOT NULL,
        quantidade_gramas REAL NOT NULL,
        tipo_refeicao TEXT,
        FOREIGN KEY (user_id) REFERENCES users (user_id),
        FOREIGN KEY (alimento_id) REFERENCES alimentos (alimento_id)
    );
    """)

    conn.commit()
    conn.close()
>>>>>>> origin/develop

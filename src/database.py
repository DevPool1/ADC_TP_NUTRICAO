import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'nutricao.db')
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def get_db_connection():
    os.makedirs(DATA_DIR, exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row 
    return conn

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        peso_kg REAL,
        altura_cm INTEGER,
        objetivo_calorias INTEGER
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alimentos (
        alimento_id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL,
        calorias INTEGER NOT NULL,
        proteinas INTEGER NOT NULL,
        hidratos INTEGER NOT NULL,
        gorduras INTEGER NOT NULL
    );
    """)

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

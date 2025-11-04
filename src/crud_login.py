import sqlite3
import os

from database import get_db_connection
from utils import hash_password, check_password


def create_user(username, password_normal, peso_kg = None, altura_cm = None, objetivo_calorias=None):
    pass_encriptada = hash_password(password_normal)
    
    sql = """INSERT INTO  users(username, pass_encriptada, peso_kg, altura_cm, objetivo_calorias) 
            VALUES (username, pass_encriptada, peso_kg, altura_cm, objetivo_calorias)"""
    


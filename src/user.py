from crud_alimentos import *
from crud_registos import *
class user:
    def __init__ (self, username, password, peso_kg, altura_cm, objetivo_calorias):
        self.username = username
        self.password = password
        self.peso_kg = peso_kg
        self.altura_cm = altura_cm
        self.objetivo_calorias = objetivo_calorias
        
    def get_food
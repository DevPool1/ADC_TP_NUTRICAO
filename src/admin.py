
import user
class Admin(user):
    def __init__ (self, username , password_plain , peso_kg = None, altura_cm = None, objetivo_calorias = None, is_admin = True):
        super().__init__(username , password_plain , peso_kg = None, altura_cm = None, objetivo_calorias = None)
        
        
    def
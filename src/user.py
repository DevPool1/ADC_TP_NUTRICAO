from utils import hash_password

class User:
    def __init__(self, username: str, password_plain: str, peso_kg: float = None, altura_cm: int = None, objetivo_calorias: int = None):
        self.__username = username
        self.__password_hash = hash_password(password_plain)
        if peso_kg is not None:
            self.__peso_kg = peso_kg
        if altura_cm is not None:
            self.__altura_cm = altura_cm
        if objetivo_calorias is not None:
            self.__objetivo_calorias = objetivo_calorias

    @property
    def username(self):
        return self._username
    
    @username.setter
    def username(self, novo_username):
        if not isinstance(novo_username) or not novo_username.strip():
            raise ValueError("Username inválido.")
        self._username = novo_username.strip()

    #getter da password_hash?
    @property
    def password_hash(self): 
        return self._password_hash
    
    #nao entendi o que faz--- altera pass? isso ta no crud_online 
    @password_hash.setter
    def password_hash(self, nova_password):
        if not isinstance(nova_password) or len(nova_password) != 64:
            raise ValueError("Hash de password inválido.")
        self._password_hash = nova_password

    @property
    def peso_kg(self):
        return self._peso_kg
    
    @peso_kg.setter
    def peso_kg(self, peso_kg_novo):
        peso_kg_novo = float(peso_kg_novo)
        if peso_kg_novo <= 0 or peso_kg_novo > 400:
            raise ValueError("Peso inválido.")
        self._peso_kg = peso_kg_novo

    @property
    def altura_cm(self): 
        return self._altura_cm
    
    @altura_cm.setter
    def altura_cm(self, altura_cm_novo):
        altura_cm_novo = int(altura_cm_novo)
        if altura_cm_novo < 50 or altura_cm_novo > 300:
            raise ValueError("Altura inválida.")
        self._altura_cm = altura_cm_novo

    @property
    def objetivo_calorias(self):
        return self._objetivo_calorias
    
    @objetivo_calorias.setter
    def objetivo_calorias(self, objetivo_calorias_novo):
        objetivo_calorias_novo = int(objetivo_calorias_novo)
        if objetivo_calorias_novo < 800 or objetivo_calorias_novo > 7000:
            raise ValueError("Objetivo de calorias inválido.")
        self._objetivo_calorias = objetivo_calorias_novo

    @property
    def imc(self):
        if not hasattr(self, "_altura_cm") or not hasattr(self, "_peso_kg"):
            return 0.0
        h_m = self.altura_cm / 100.0
        return round(self.peso_kg / (h_m * h_m), 2)

    def categoria_imc(self):
        imc = self.imc
        if imc == 0: return "Indefinido"
        if imc < 18.5: return "Baixo peso"
        if imc < 25: return "Normal"
        if imc < 30: return "Excesso de peso"
        return "Obesidade"

    def calorias_restantes(self, consumidas):
        if not hasattr(self, "_objetivo_calorias"):
            return 0
        return int(self.objetivo_calorias - consumidas)

    def verify_password(self, password_plain):
        return self.password_hash == hash_password(password_plain)

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "peso_kg": getattr(self, "_peso_kg", None),
            "altura_cm": getattr(self, "_altura_cm", None),
            "objetivo_calorias": getattr(self, "_objetivo_calorias", None),
        }
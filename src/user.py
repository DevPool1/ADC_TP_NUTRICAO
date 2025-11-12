from utils import hash_password
class User:
    def __init__(self, username: str, password_plain: str,
                 peso_kg: float = None, altura_cm: int = None,
                 objetivo_calorias: int = None):
        self._password_hash = hash_password(password_plain)
        self.username = username          
        if peso_kg is not None:
            self.peso_kg = peso_kg        
        if altura_cm is not None:
            self.altura_cm = altura_cm    
        if objetivo_calorias is not None:
            self.objetivo_calorias = objetivo_calorias  

    # ------------ username ------------
    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, novo_username):
        if not isinstance(novo_username, str) or not novo_username.strip():
            raise ValueError("Username inválido.")
        self._username = novo_username.strip()

    # ------------ password (sem getter / sem verify) ------------
    def set_password(self, nova_password_plain):
        self._password_hash = hash_password(nova_password_plain)

    # ------------ peso_kg ------------
    @property
    def peso_kg(self):
        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, novo_peso_kg):
        peso_convertido = float(novo_peso_kg)
        if peso_convertido <= 0 or peso_convertido > 400:
            raise ValueError("Peso inválido.")
        self._peso_kg = peso_convertido

    # ------------ altura_cm ------------
    @property
    def altura_cm(self):
        return self._altura_cm

    @altura_cm.setter
    def altura_cm(self, nova_altura_cm):
        altura_convertida = int(nova_altura_cm)
        if altura_convertida < 50 or altura_convertida > 300:
            raise ValueError("Altura inválida.")
        self._altura_cm = altura_convertida

    # ------------ objetivo_calorias ------------
    @property
    def objetivo_calorias(self):
        return self._objetivo_calorias

    @objetivo_calorias.setter
    def objetivo_calorias(self, novo_objetivo_calorias):
        objetivo_convertido = int(novo_objetivo_calorias)
        if objetivo_convertido < 800 or objetivo_convertido > 7000:
            raise ValueError("Objetivo de calorias inválido.")
        self._objetivo_calorias = objetivo_convertido

    # ------------ IMC ------------
    @property
    def imc(self):
        if not hasattr(self, "_altura_cm") or not hasattr(self, "_peso_kg"):
            return 0.0
        altura_metros = self.altura_cm / 100.0
        return round(self.peso_kg / (altura_metros * altura_metros), 2)

    def categoria_imc(self):
        imc = self.imc
        if imc <= 0:
            return "Indefinido"
        if imc < 16:
            return "Magreza grave"
        if imc < 17:
            return "Magreza moderada"
        if imc < 18.5:
            return "Magreza ligeira"
        if imc < 25:
            return "Peso normal"
        if imc < 30:
            return "Pré-obesidade"
        if imc < 35:
            return "Obesidade ligeira"
        if imc < 40:
            return "Obesidade moderada"
        return "Obesidade mórbida"

    # ------------ calorias restantes ------------
    def calorias_restantes(self, calorias_consumidas):
        if not hasattr(self, "_objetivo_calorias"):
            return 0
        calorias_consumidas_float = float(calorias_consumidas)
        restantes = self.objetivo_calorias - calorias_consumidas_float
        return max(0, int(round(restantes)))

    # ------------ dicionario ------------
    def to_dict(self):
        return {
            "username": self.username,
            "peso_kg": getattr(self, "_peso_kg", None),
            "altura_cm": getattr(self, "_altura_cm", None),
            "objetivo_calorias": getattr(self, "_objetivo_calorias", None),
        }

 
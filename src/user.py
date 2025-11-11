from utils import hash_password

class User:
    def __init__(self, username: str, password_plain: str, peso_kg: float = None, altura_cm: int = None, objetivo_calorias: int = None):
        self.username = username
        self.password_hash = hash_password(password_plain)
        if peso_kg is not None:
            self.peso_kg = peso_kg
        if altura_cm is not None:
            self.altura_cm = altura_cm
        if objetivo_calorias is not None:
            self.objetivo_calorias = objetivo_calorias

    @property
    def username(self) -> str: return self._username
    @username.setter
    def username(self, v: str) -> None:
        if not isinstance(v, str) or not v.strip():
            raise ValueError("Username inválido.")
        self._username = v.strip()

    @property
    def password_hash(self) -> str: return self._password_hash
    @password_hash.setter
    def password_hash(self, v: str) -> None:
        if not isinstance(v, str) or len(v) != 64:
            raise ValueError("Hash de password inválido.")
        self._password_hash = v

    @property
    def peso_kg(self) -> float: return self._peso_kg
    @peso_kg.setter
    def peso_kg(self, v: float) -> None:
        v = float(v)
        if v <= 0 or v > 400:
            raise ValueError("Peso inválido.")
        self._peso_kg = v

    @property
    def altura_cm(self) -> int: return self._altura_cm
    @altura_cm.setter
    def altura_cm(self, v: int) -> None:
        v = int(v)
        if v < 50 or v > 300:
            raise ValueError("Altura inválida.")
        self._altura_cm = v

    @property
    def objetivo_calorias(self) -> int: return self._objetivo_calorias
    @objetivo_calorias.setter
    def objetivo_calorias(self, v: int) -> None:
        v = int(v)
        if v < 800 or v > 7000:
            raise ValueError("Objetivo de calorias inválido.")
        self._objetivo_calorias = v

    @property
    def imc(self) -> float:
        if not hasattr(self, "_altura_cm") or not hasattr(self, "_peso_kg"):
            return 0.0
        h_m = self.altura_cm / 100.0
        return round(self.peso_kg / (h_m * h_m), 2)

    def categoria_imc(self) -> str:
        imc = self.imc
        if imc == 0: return "Indefinido"
        if imc < 18.5: return "Baixo peso"
        if imc < 25: return "Normal"
        if imc < 30: return "Excesso de peso"
        return "Obesidade"

    def calorias_restantes(self, consumidas: float) -> int:
        if not hasattr(self, "_objetivo_calorias"):
            return 0
        return int(self.objetivo_calorias - consumidas)

    def verify_password(self, password_plain: str) -> bool:
        return self.password_hash == hash_password(password_plain)

    def to_dict(self) -> dict:
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "peso_kg": getattr(self, "_peso_kg", None),
            "altura_cm": getattr(self, "_altura_cm", None),
            "objetivo_calorias": getattr(self, "_objetivo_calorias", None),
        }
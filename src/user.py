class User:
    def __init__(self, username: str, password: str,
                 peso_kg: float, altura_cm: float, objectivo_calorias: int):
        self.username = username
        self.password = password
        self.peso_kg = peso_kg
        self.altura_cm = altura_cm
        self.objectivo_calorias = objectivo_calorias

    @property
    def username(self) -> str: return self._username
    @username.setter
    def username(self, v: str) -> None:
        if not isinstance(v, str) or not v.strip(): raise ValueError("O username não pode ser vazio.")
        self._username = v.strip()

    @property
    def password(self) -> str: return self._password
    @password.setter
    def password(self, v: str) -> None:
        if not isinstance(v, str) or not v: raise ValueError("A password não pode ser vazia.")
        self._password = v

    @property
    def peso_kg(self) -> float: return self._peso_kg
    @peso_kg.setter
    def peso_kg(self, v: float) -> None:
        v = float(v)
        if v <= 0: raise ValueError("O peso (kg) tem de ser > 0.")
        self._peso_kg = v

    @property
    def altura_cm(self) -> float: return self._altura_cm
    @altura_cm.setter
    def altura_cm(self, v: float) -> None:
        v = float(v)
        if v <= 0: raise ValueError("A altura (cm) tem de ser > 0.")
        self._altura_cm = v

    @property
    def objectivo_calorias(self) -> int: return self._objectivo_calorias
    @objectivo_calorias.setter
    def objectivo_calorias(self, v: int) -> None:
        v = int(v)
        if v <= 0: raise ValueError("O objectivo de calorias tem de ser > 0.")
        self._objectivo_calorias = v

    @property
    def imc(self) -> float:
        h = self.altura_cm / 100.0
        return round(self.peso_kg / (h * h), 2)

    def calorias_restantes(self, consumidas: int) -> int:
        return self.objectivo_calorias - int(consumidas)
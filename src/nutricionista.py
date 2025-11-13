from user import user
class nutricionista(user):
    def __init__(self, username, password, peso_kg, altura_cm, objetivo_calorias, certificacao, experiencia_anos):
        super().__init__(username, password, peso_kg, altura_cm, objetivo_calorias)
        self.certificacao = certificacao
        self.experiencia_anos = experiencia_anos
        self.utilizadores = []
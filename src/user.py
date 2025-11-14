class user:
    def __init__ (self, username, password, peso_kg, altura_cm, objetivo_calorias):
        """
        Inicializa um novo objeto utilizador com os dados fornecidos.

        :param username: Nome de utilizador do utilizador
        :type username: str
        :param password: Palavra-passe do utilizador
        :type password: str
        :param peso_kg: Peso do utilizador em quilogramas
        :type peso_kg: int
        :param altura_cm: Altura do utilizador em centímetros
        :type altura_cm: int
        :param objetivo_calorias: Objetivo diário de calorias do utilizador
        :type objetivo_calorias: int
        :return: None
        :rtype: None

        """
        self.username = username
        self.password = password
        self.peso_kg = peso_kg
        self.altura_cm = altura_cm
        self.objetivo_calorias = objetivo_calorias
        
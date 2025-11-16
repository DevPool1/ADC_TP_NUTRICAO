class User:
    def __init__(self, username: str, peso_kg: float = None, altura_cm: int = None, objetivo_calorias: int = None):
        """Inicializa um objeto User com atributos básicos de um utilizador.
        
        :param username: Nome do utilizador
        :type username: str
        :param peso_kg: Peso do utilizador em kg
        :type peso_kg: float
        :param altura_cm: Altura do utilizador em cm
        :type altura_cm: int
        :param objetivo_calorias: Objetivo diário de calorias
        :type objetivo_calorias: int
        :return: None
        :rtype: None

        """
        self.__username = None
        self.__peso_kg = None
        self.__altura_cm = None
        self.__objetivo_calorias = None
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
        """
        Obtém o nome do utilizador.
        
        :return: Nome do utilizador.
        :rtype: str
        
        """

        return self._username

    @username.setter
    def username(self, novo_username):
        """
        Define o nome do utilizador.
        
        :param novo_username: Novo nome do utilizador.
        :type novo_username: str
        :return: None
        :rtype: None

        """
        if not isinstance(novo_username, str) or not novo_username.strip():
            raise ValueError("Username inválido.")
        self._username = novo_username.strip()

    # ------------ peso_kg ------------
    @property
    def peso_kg(self):
        """
        Obtém o peso do utilizador em kg.
        
        :return: Peso do utilizador em kg.
        :rtype: float

        """

        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, novo_peso_kg):
        """
        Define o peso do utilizador em kg.
        
        :param novo_peso_kg: Novo peso do utilizador em kg.
        :type novo_peso_kg: float
        :return: None
        :rtype: None

        """
        peso_convertido = float(novo_peso_kg)
        if peso_convertido <= 0 or peso_convertido > 400:
            raise ValueError("Peso inválido.")
        self._peso_kg = peso_convertido

    # ------------ altura_cm ------------
    @property
    def altura_cm(self):
        """
        Obtém a altura do utilizador em cm.
        
        :return: Altura do utilizador em cm.
        :rtype: int

        """
        return self._altura_cm

    @altura_cm.setter
    def altura_cm(self, nova_altura_cm):
        """
        Define a altura do utilizador em cm.
        
        :param nova_altura_cm: Nova altura do utilizador em cm.
        :type nova_altura_cm: int
        :return: None
        :rtype: None

        """
        altura_convertida = int(nova_altura_cm)
        if altura_convertida < 50 or altura_convertida > 300:
            raise ValueError("Altura inválida.")
        self._altura_cm = altura_convertida

    # ------------ objetivo_calorias ------------
    @property
    def objetivo_calorias(self):
        """
        Obtém o objetivo diário de calorias do utilizador.
        
        :return: Objetivo diário de calorias.
        :rtype: int

        """
        return self._objetivo_calorias

    @objetivo_calorias.setter
    def objetivo_calorias(self, novo_objetivo_calorias):
        """
        Define o objetivo diário de calorias do utilizador.
        
        :param novo_objetivo_calorias: Novo objetivo diário de calorias.
        :type novo_objetivo_calorias: int
        :return: None
        :rtype: None

        """
        objetivo_convertido = int(novo_objetivo_calorias)
        if objetivo_convertido < 800 or objetivo_convertido > 7000:
            raise ValueError("Objetivo de calorias inválido.")
        self._objetivo_calorias = objetivo_convertido

    # ------------ IMC ------------
    @property
    def imc(self):
        """
        Calcula o Índice de Massa Corporal (IMC) do utilizador.

        :return: IMC do utilizador.
        :rtype: float

        """
        if self._altura_cm is None or self._peso_kg is None:
            return 0.0
        altura_metros = self.altura_cm / 100.0
        return round(self.peso_kg / (altura_metros * altura_metros), 2)

    def categoria_imc(self):
        """
        Determina a categoria do Índice de Massa Corporal (IMC) do utilizador.

        :return: Categoria do IMC.
        :rtype: str

        """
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
        """
        Calcula as calorias restantes com base no objetivo diário e nas calorias consumidas.

        :param calorias_consumidas: Calorias consumidas até o momento.
        :type calorias_consumidas: float
        :return: Calorias restantes.
        :rtype: int

        """
        if self._objetivo_calorias is None:
            return 0
        calorias_consumidas_float = float(calorias_consumidas)
        restantes = self.objetivo_calorias - calorias_consumidas_float
        return max(0, int(round(restantes)))

    # ------------ dicionário ------------
    def to_dict(self):
        """
        Converte os atributos do utilizador em um dicionário.

        :return: Dicionário com os atributos do utilizador.
        :rtype: dict

        """
        return {
            "username": self.username,
            "peso_kg": self._peso_kg,
            "altura_cm": self._altura_cm,
            "objetivo_calorias": self._objetivo_calorias,
        }
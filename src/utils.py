import hashlib
import os


def hash_password(password):
    """
    Faz o hash da palavra-passe a utilizar SHA-256.

    :param password: Palavra-passe em texto simples
    :type password: str
    :return: Hash da palavra-passe
    :rtype: str

    """
    sha256 = hashlib.sha256(password.encode('utf-8'))
    return sha256.hexdigest()


def check_password(hashed_password, user_password):
    """
    Verifica se a palavra-passe fornecida corresponde ao hash armazenado.

    :param hashed_password: Hash da palavra-passe armazenada
    :type hashed_password: str
    :param user_password: Palavra-passe em texto simples fornecida pelo utilizador
    :type user_password: str
    :return: True se as palavras-passe corresponderem, False caso contrário
    :rtype: bool

    """
    return hashed_password == hash_password(user_password)


def clear_screen():
    """
    Limpa a consola/terminal.
<<<<<<< HEAD
    
=======

>>>>>>> origin/develop
    """
    os.system('cls' if os.name == 'nt' else 'clear')

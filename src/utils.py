import hashlib
import os

def hash_password(password):

    sha256 = hashlib.sha256(password.encode('utf-8'))
    return sha256.hexdigest()

def check_password(hashed_password, user_password):
    return hashed_password == hash_password(user_password)
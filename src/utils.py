import hashlib
import os

def hash_password(password):

    sha256 = hashlib.sha256(password.encode('utf-8'))
    return sha256.hexdigest()
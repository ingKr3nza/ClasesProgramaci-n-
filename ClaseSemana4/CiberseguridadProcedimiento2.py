import hashlib
import os

def hashear_password(pasword):
    salt = os.urandom(16)

    pasword_salt = pasword.encode('utf-8') + salt

    hash_resultante = hashlib.sha256(pasword_salt).hexdigest()

    return hash_resultante

print(f"Resultado del hashing: {hashear_password('admin12')}")
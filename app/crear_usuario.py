"""Uso: python -m app.crear_usuario CORREO ROL (ROL = admin o usuario)"""
import getpass
import sys
from .auth import hash_password
from .db import conectar

correo, rol = sys.argv[1], sys.argv[2]
password = getpass.getpass("Contraseña (8 a 64 caracteres): ")
if not 8 <= len(password) <= 64:
    sys.exit("La contraseña debe tener de 8 a 64 caracteres")

with conectar() as con:
    con.execute(
        "INSERT INTO usuarios (correo, password_hash, rol) VALUES (%s, %s, %s)",
        (correo, hash_password(password), rol),
    )
print(f"Usuario {correo} creado con rol {rol}")

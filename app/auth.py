import datetime as dt
import bcrypt
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from .config import JWT_HORAS, JWT_SECRET

bearer = HTTPBearer(auto_error=False)

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verificar_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode(), password_hash.encode())

def crear_token(usuario_id: int, rol: str) -> str:
    vence = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=JWT_HORAS)
    return jwt.encode({"sub": str(usuario_id), "rol": rol, "exp": vence}, JWT_SECRET, algorithm="HS256")

def usuario_actual(cred: HTTPAuthorizationCredentials | None = Depends(bearer)) -> dict:
    """Dependencia: exige un token válido y devuelve id y rol."""
    if cred is None:
        raise HTTPException(401, "Falta el token")
    try:
        datos = jwt.decode(cred.credentials, JWT_SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Token inválido o vencido")
    return {"id": int(datos["sub"]), "rol": datos["rol"]}

def solo_admin(usuario: dict = Depends(usuario_actual)) -> dict:
    """Dependencia: además del token, exige rol admin."""
    if usuario["rol"] != "admin":
        raise HTTPException(403, "Solo el admin tiene acceso")
    return usuario

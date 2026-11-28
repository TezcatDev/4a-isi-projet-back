import jwt
import hashlib
import hmac
import os
from datetime import datetime, timedelta, timezone
from typing import Optional


SECRET_KEY = os.getenv("SECRET_KEY", "?????????")
ALGORITHM = "HS256"
TOKEN_TTL = timedelta(hours=24)
nb_iterations = 200000


def hash_password(password: str)-> str:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, nb_iterations)
    return f"{salt.hex()}${dk.hex()}"


def verify_password(password: str, stored: str)->bool:
    try:
        salt_hex, key_hex = stored.split("$")
        salt = bytes.fromhex(salt_hex)
    except ValueError:
        return False
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, nb_iterations)
    return hmac.compare_digest(key.hex(), key_hex)


def create_token(user_id: int)->str:
    payload = {"sub": str(user_id), "exp": datetime.now(timezone.utc) + TOKEN_TTL}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str)->Optional[int]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None

try:
    from jose import jwt
except ImportError:
    jwt = None

import hashlib
import hmac
import os
import binascii
try:
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    _use_passlib = True
except ImportError:
    pwd_context = None
    _use_passlib = False

SECRET_KEY = "your-secret-key-here"
ALGORITHM = "HS256"


def hash_password(password: str):
    return pwd_context.hash(password)



def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)



def create_access_token(data: dict):
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
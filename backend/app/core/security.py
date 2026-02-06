"""
security.py
----------------
Handles:
- Password hashing
- Password verification
- JWT token creation
"""

from passlib.context import CryptContext
from jose import JWTError, jwt
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

# bcrypt hashing config
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Convert plain password → hashed password"""
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """Check if password matches hash"""
    return pwd_context.verify(password, hashed)


def create_token(data: dict) -> str:
    """Generate JWT token"""
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str):
    """
    Decode JWT and return payload
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

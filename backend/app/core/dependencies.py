"""
Dependencies
-------------
Used to protect routes
"""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.security import decode_token
from app.dao import user_dao
from app.config.database import get_db

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db=Depends(get_db)
):
    """
    Extract user from JWT token
    """

    token = credentials.credentials
    payload = decode_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = user_dao.get_user_by_id(db, payload["user_id"])

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


def get_admin_user(current_user=Depends(get_current_user)):
    """
    Allow only admin
    """
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin only")

    return current_user

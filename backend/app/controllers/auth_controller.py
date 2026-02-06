"""
Auth Controller
----------------
Handles HTTP requests only.
NO business logic here.
"""

from fastapi import APIRouter, Depends, HTTPException
from app.config.database import get_db
from app.services import user_service
from app.schemas.user_schema import UserRegister, UserLogin

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(user: UserRegister, db=Depends(get_db)):
    return user_service.register_user(db, user)


@router.post("/login")
def login(user: UserLogin, db=Depends(get_db)):
    result = user_service.login_user(db, user)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return result

"""
Auth Controller
----------------
Handles HTTP requests only.
NO business logic here.
"""

from app.core.security import create_token
from fastapi import APIRouter, Depends, HTTPException
from app.config.database import get_db
from app.services import user_service
from app.schemas.user_schema import UserRegister, UserLogin
from app.schemas.user_schema import UserLogin


# router = APIRouter(prefix="/auth", tags=["Auth"])
router = APIRouter(tags=["Auth"])



@router.post("/register")
def register(user: UserRegister, db=Depends(get_db)):
    return user_service.register_user(db, user)


@router.post("/login")
def login(user: UserLogin, db=Depends(get_db)):
    db_user = user_service.authenticate(db, user.email, user.password)

    token = create_token({
        "user_id": db_user["id"],
        "role": db_user["role"]
    })

    return {"access_token": token}


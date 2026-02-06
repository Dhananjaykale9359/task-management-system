"""
Service Layer
--------------
Contains business logic.

Responsibilities:
- Validate user
- Hash password
- Call DAO
- Generate JWT
"""

from app.dao import user_dao
from app.core.security import hash_password, verify_password, create_token


def register_user(db, user):
    """
    Handles user registration logic
    """

    # hash password before storing
    hashed = hash_password(user.password)

    return user_dao.create_user(
        db,
        user.name,
        user.email,
        hashed,
        user.role
    )


def login_user(db, user):
    """
    Handles login logic
    """

    db_user = user_dao.get_user_by_email(db, user.email)

    if not db_user:
        return None

    # verify password
    if not verify_password(user.password, db_user["password"]):
        return None

    # generate JWT token
    token = create_token({"user_id": db_user["id"]})

    return {"access_token": token}

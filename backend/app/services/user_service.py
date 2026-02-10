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



def get_all_employees(db):
    query = """
        SELECT id, name, email
        FROM users
        WHERE role = 'employee'
    """

    db.execute(query)
    return db.fetchall()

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
    
    token = create_token({
        "user_id": db_user["id"],
        "role": db_user["role"]
    })


    return {"access_token": token}


def authenticate(db, email: str, password: str):
    """
    Authenticate user credentials.
    Returns user dict if valid, else None.
    """

    # Fetch user by email
    user = user_dao.get_user_by_email(db, email)

    if not user:
        return None

    # Verify password
    if not verify_password(password, user["password"]):
        return None

    return user

def get_all_employees(db):
    query = """
        SELECT id, name, email
        FROM users
        WHERE role = 'employee'
    """

    db.execute(query)

    employees = db.fetchall()

    return employees


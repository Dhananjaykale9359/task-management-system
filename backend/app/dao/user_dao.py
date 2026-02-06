"""
user_dao.py
----------------
DAO = Data Access Object

This file ONLY handles database queries.
NO business logic.
NO FastAPI code.

Responsibilities:
- Insert user
- Fetch user
"""

# Create new user in DB
def create_user(db, name, email, password, role):
    """
    Inserts a new user into the database.

    Args:
        db: database cursor
        name: user's name
        email: unique email
        password: hashed password
        role: admin/employee

    Returns:
        inserted user id
    """
    query = """
        INSERT INTO users (name, email, password, role)
        VALUES (%s, %s, %s, %s)
        RETURNING id
    """
    db.execute(query, (name, email, password, role))
    return db.fetchone()


# Fetch user using email (used during login)
def get_user_by_email(db, email):
    """
    Fetch user by email.

    Returns:
        user record or None
    """
    query = "SELECT * FROM users WHERE email=%s"
    db.execute(query, (email,))
    return db.fetchone()


# Fetch user using id (used for token validation later)
def get_user_by_id(db, user_id):
    query = "SELECT * FROM users WHERE id=%s"
    db.execute(query, (user_id,))
    return db.fetchone()

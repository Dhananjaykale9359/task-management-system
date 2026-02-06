"""
Service Layer
--------------
Business logic here
Role checks here
Calls DAO
"""

from app.dao import task_dao


def create_task(db, task):
    return task_dao.create_task(db, task)


def get_tasks_for_admin(db, page: int, limit: int):
    """
    Fetch tasks for admin with pagination
    """

    offset = (page - 1) * limit
    return task_dao.get_all_tasks(db, limit, offset)


def get_tasks_for_employee(db, user_id):
    return task_dao.get_tasks_by_user(db, user_id)


def update_task_status(db, task_id, status):
    task_dao.update_status(db, task_id, status)


def delete_task(db, task_id):
    task_dao.delete_task(db, task_id)
    

# ======================================================
# FILTER TASKS (Business Logic Layer)
# ======================================================

def filter_tasks(db, status):
    """
    Service layer for filtering tasks.

    Calls DAO function.

    Args:
        db: database cursor
        status: task status

    Returns:
        filtered tasks
    """

    return task_dao.get_tasks_by_status(db, status)


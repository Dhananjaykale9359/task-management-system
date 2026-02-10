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


# def get_tasks_for_employee(db, user_id: int):
#     return db.query(Task).filter(Task.user_id == user_id).all()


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


def update_progress(db, task_id, progress):
    """
    Update task progress and auto-adjust status.

    Rules:
    - 0        → Pending
    - 1-99     → In Progress
    - 100      → Completed
    """

    # Decide status based on progress
    if progress == 0:
        status = "Pending"
    elif 0 < progress < 100:
        status = "In Progress"
    else:  # progress == 100
        status = "Completed"

    # Update both progress and status
    task_dao.update_progress(db, task_id, progress)
    task_dao.update_status(db, task_id, status)

def add_comment(db, task_id, user_id, comment):
    """
    Business logic to add a comment to a task.
    """
    task_dao.add_comment(db, task_id, user_id, comment)


def get_comments(db, task_id):
    """
    Business logic to fetch comments of a task.
    """
    return task_dao.get_comments(db, task_id)


def admin_update_task(db, task_id, data):
    task_dao.update_task_details(db, task_id, data)

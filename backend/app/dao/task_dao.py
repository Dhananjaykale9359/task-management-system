"""
DAO Layer
---------
ONLY SQL queries here
NO business logic
"""


# Insert new task
def create_task(db, task):
    query = """
        INSERT INTO tasks (title, description, user_id, due_date)
        VALUES (%s, %s, %s, %s)
        RETURNING id
    """
    db.execute(query, (
        task.title,
        task.description,
        task.user_id,
        task.due_date
    ))
    return db.fetchone()


# Get all tasks (admin)
def get_all_tasks(db, limit, offset):
    """
    Fetch tasks with pagination
    """
    query = """
        SELECT * FROM tasks
        ORDER BY id
        LIMIT %s OFFSET %s
    """
    db.execute(query, (limit, offset))
    return db.fetchall()


# Get tasks by user (employee)
def get_tasks_by_user(db, user_id):
    db.execute("SELECT * FROM tasks WHERE user_id=%s", (user_id,))
    return db.fetchall()


# Update status
def update_status(db, task_id, status):
    db.execute(
        "UPDATE tasks SET status=%s WHERE id=%s",
        (status, task_id)
    )


# Delete task
def delete_task(db, task_id):
    db.execute("DELETE FROM tasks WHERE id=%s", (task_id,))


# ======================================================
# FILTER TASKS BY STATUS
# ======================================================

def get_tasks_by_status(db, status):
    """
    Fetch tasks based on status.

    Example:
        status = "Completed"

    SQL:
        SELECT * FROM tasks WHERE status='Completed'

    Args:
        db: database cursor
        status: task status to filter

    Returns:
        list of tasks
    """

    query = "SELECT * FROM tasks WHERE status=%s"
    db.execute(query, (status,))
    return db.fetchall()

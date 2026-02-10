# def add_comment(db, task_id, user_id, comment):
#     """
#     Add a new comment to a task.
#     """
#     query = """
#         INSERT INTO comments (task_id, user_id, comment)
#         VALUES (%s, %s, %s)
#     """
#     db.execute(query, (task_id, user_id, comment))
    

# def get_comments(db, task_id):
#     """
#     Fetch all comments for a given task.
#     """
#     db.execute(
#         "SELECT * FROM comments WHERE task_id=%s ORDER BY created_at ASC",
#         (task_id,)
#     )
#     return db.fetchall()


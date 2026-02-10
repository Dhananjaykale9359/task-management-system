"""
Task Controller
----------------
Handles HTTP only
"""

from fastapi import APIRouter, Depends
from app.config.database import get_db
from app.schemas.task_schema import TaskCreate, TaskUpdateStatus, TaskProgressUpdate
from app.services import task_service
from app.core.dependencies import get_admin_user
from app.core.dependencies import get_current_user  

from app.schemas.task_schema import AdminTaskUpdate

from app.schemas.task_schema import CommentCreate


# Import Query utility to define validation rules and defaults for query parameters
from fastapi import Query

# router = APIRouter(prefix="/tasks", tags=["Tasks"])

router = APIRouter()


@router.post("/")
def create_task(
    task: TaskCreate,
    db=Depends(get_db),
    user=Depends(get_admin_user)
):
    """
    Create new task.
    Returns clean response instead of raw DB output.
    """

    result = task_service.create_task(db, task)

    return {
        "message": "Task created successfully",
        "task_id": result["id"]
    }



# GET endpoint to fetch all tasks (Admin access only)
@router.get("/")
def get_all_tasks(
    # Page number for pagination
    # Default = 1
    # ge=1 ensures page cannot be less than 1
    page: int = Query(1, ge=1),

    # Number of records per page
    # Default = 5
    # le=50 restricts maximum limit to 50 to avoid heavy DB load
    limit: int = Query(5, le=50),

    # Database dependency injection
    # Automatically provides DB session for each request
    db=Depends(get_db),

    # Security dependency
    # Ensures only authenticated admin users can access this endpoint
    user=Depends(get_admin_user)
):
    # Call service layer method to fetch paginated tasks for admin
    # Keeps controller clean and business logic inside service
    return task_service.get_tasks_for_admin(db, page, limit)


@router.get("/me")
def get_my_tasks(
    db=Depends(get_db),
    current_user=Depends(get_current_user)
):
    return task_service.get_tasks_for_employee(db, current_user["id"])


@router.patch("/{task_id}")
def update_status(
    task_id: int,
    data: TaskUpdateStatus,
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    task_service.update_task_status(db, task_id, data.status)
    return {"message": "Task status updated successfully"}


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db=Depends(get_db),
    user=Depends(get_admin_user)  # 🔐 admin only
):
    task_service.delete_task(db, task_id)
    return {"message": "Task deleted successfully"}


# ======================================================
# FILTER TASKS ROUTE (Admin only)
# ======================================================

@router.get("/filter")
def filter_tasks(
    status: str,                     # query param
    db=Depends(get_db),
    user=Depends(get_admin_user)     # only admin allowed
):
    """
    API Endpoint:
        GET /tasks/filter?status=Completed

    Only admin can filter all tasks.
    """

    return task_service.filter_tasks(db, status)


@router.patch("/{task_id}/progress")
def update_progress(
    task_id: int,
    data: TaskProgressUpdate,
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    """
    Update task progress percentage.
    Only logged-in users allowed.
    """
    task_service.update_progress(db, task_id, data.progress)
    return {"message": "Progress updated"}

@router.post("/{task_id}/comments")
def add_comment(
    task_id: int,
    data: CommentCreate,           # contains: comment text
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    """
    Add a comment to a task
    """
    task_service.add_comment(db, task_id, user["id"], data.comment)
    return {"message": "Comment added successfully"}

@router.get("/{task_id}/comments")
def get_comments(
    task_id: int,
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    """
    View all comments of a task
    """
    return task_service.get_comments(db, task_id)


@router.put("/{task_id}/admin")
def admin_update_task(
    task_id: int,
    data: AdminTaskUpdate,
    db=Depends(get_db),
    user=Depends(get_admin_user),
):
    task_service.admin_update_task(db, task_id, data)
    return {"message": "Task updated successfully"}

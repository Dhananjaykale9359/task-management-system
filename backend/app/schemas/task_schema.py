"""
Task Schemas
------------
Used for request/response validation
"""

from pydantic import BaseModel, Field
from datetime import date
from typing import Optional
from typing import Literal

class TaskCreate(BaseModel):
    title: str
    description: str
    user_id: int
    due_date: date



class TaskProgressUpdate(BaseModel):
    """
    Progress must be between 0 and 100
    """
    progress: int = Field(..., ge=0, le=100)




class TaskUpdateStatus(BaseModel):
    status: str  # Pending / In Progress / Completed
    
class TaskUpdateStatus(BaseModel):
     # Status field accepts ONLY the specified values
    # Prevents invalid or unexpected statuses from clients
    # Helps with validation + Swagger auto-documentation
    # Allowed values: "Pending", "In Progress", "Completed"
    status: Literal["Pending", "In Progress", "Completed"]


class CommentCreate(BaseModel):
    """
    Schema for adding a new comment to a task
    """
    comment: str
    
class AdminTaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    user_id: Optional[int]
    due_date: Optional[date]
"""
Task Schemas
------------
Used for request/response validation
"""

from pydantic import BaseModel
from datetime import date
from typing import Literal

class TaskCreate(BaseModel):
    title: str
    description: str
    user_id: int
    due_date: date


class TaskUpdateStatus(BaseModel):
    status: str  # Pending / In Progress / Completed
    
class TaskUpdateStatus(BaseModel):
     # Status field accepts ONLY the specified values
    # Prevents invalid or unexpected statuses from clients
    # Helps with validation + Swagger auto-documentation
    # Allowed values: "Pending", "In Progress", "Completed"
    status: Literal["Pending", "In Progress", "Completed"]

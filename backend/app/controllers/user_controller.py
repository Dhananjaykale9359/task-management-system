from fastapi import APIRouter, Depends
from app.config.database import get_db
from app.core.dependencies import get_admin_user
from app.services import user_service

router = APIRouter()

@router.get("/employees")
def get_employees(
    db = Depends(get_db),
    user = Depends(get_admin_user)
):
    return user_service.get_all_employees(db)

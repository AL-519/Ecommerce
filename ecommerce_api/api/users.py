# api/users.py
from fastapi import APIRouter, Depends
from models.user_models import User
from core.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me")
def get_my_profile(current_user: User = Depends(get_current_user)):
    """Returns the profile of the currently logged-in user."""
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "address": current_user.address,
        "is_admin": current_user.is_admin  # The frontend needs this!
    }

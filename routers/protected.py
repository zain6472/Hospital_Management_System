from typing import Annotated
from fastapi import APIRouter, Depends
from auth import get_current_active_user
from models.users import User
from schemas.users import UserRead


router = APIRouter(prefix="/protected", tags=["Protected"])


@router.get("/me", response_model=UserRead)
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return current_user

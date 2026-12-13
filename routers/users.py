from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from database import SessionDep
from models.users import User
from schemas.users import UserCreate, UserRead
from auth import get_password_hash
from auth import get_current_admin_user  
router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/create",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    data: UserCreate,
    session: SessionDep,
    current_user: User = Depends(get_current_admin_user)
):
    existing_user = session.exec(
        select(User).where(
            (User.username == data.username) |
            (User.email == data.email)
        )
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists"
        )

    new_user = User(
        username=data.username,
        email=data.email,
        full_name=data.full_name,
        hashed_password=get_password_hash(data.password),
        role=data.role.value,
        disabled=False
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user

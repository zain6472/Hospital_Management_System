
from sqlmodel import SQLModel
from enum import Enum


class UserRole(str, Enum):
    admin = "admin"
    manager = "manager"
    user = "user"


class UserCreate(SQLModel):
    username: str
    email: str
    full_name: str
    password: str
    role: UserRole = UserRole.user


class UserRead(SQLModel):
    id: int
    username: str
    email: str
    full_name: str
    disabled: bool
    role: str

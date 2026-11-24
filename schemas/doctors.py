from datetime import datetime
from sqlmodel import SQLModel


class DoctorUpdate(SQLModel):
    name: str | None = None
    age: int | None = None
from datetime import datetime
from sqlmodel import SQLModel


class PatientUpdate(SQLModel):
    name: str | None = None
    phone: str | None = None
    age: int | None = None
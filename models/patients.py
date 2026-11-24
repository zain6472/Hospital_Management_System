from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship


class Patient(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    phone: str
    age: int
    appointments: list["Appointment"] = Relationship(back_populates="patient")
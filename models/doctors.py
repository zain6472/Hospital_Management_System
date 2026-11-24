from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship


class Doctor(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    age: int
    appointments: list["Appointment"] = Relationship(back_populates="doctor")
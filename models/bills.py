from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
from models.appointments import Appointment


class Bill(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    appointment_id: int = Field(foreign_key="appointment.id")
    amount: float
    appointment: Appointment | None = Relationship(back_populates="bills")
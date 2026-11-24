from datetime import datetime
from sqlmodel import SQLModel


class AppointmentUpdate(SQLModel):
    doctor_id: int | None = None
    patient_id: int | None = None
    appointment_date: datetime | None = None
    reason: str | None = None
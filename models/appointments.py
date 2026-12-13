from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
from models.doctors import Doctor
from models.patients import Patient


class Appointment(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    doctor_id: int = Field(foreign_key="doctor.id")
    patient_id: int = Field(foreign_key="patient.id")
    appointment_date: datetime
    reason: str

    doctor: Doctor | None = Relationship(back_populates="appointments")
    patient: Patient | None = Relationship(back_populates="appointments")
    bills: list["Bill"] = Relationship(back_populates="appointment")
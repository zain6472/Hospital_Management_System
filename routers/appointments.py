from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from database import SessionDep
from models.users import User
from auth import get_current_admin_user, get_current_manager_user
from models.doctors import Doctor
from models.patients import Patient
from models.appointments import Appointment
from schemas.appointments import AppointmentUpdate

router = APIRouter(prefix="/appointments",tags=["Appointments"])


@router.post("/")
def create_appointment(appointment: Appointment, session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):

    doctor = session.get(Doctor, appointment.doctor_id)
    patient = session.get(Patient, appointment.patient_id)

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    session.add(appointment)
    session.commit()
    session.refresh(appointment)

    return appointment


@router.get("/")
def get_appointments(session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):
    appointments = session.exec(select(Appointment)).all()
    return appointments


@router.get("/{appointment_id}")
def get_appointment(appointment_id: int, session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):
    appointment = session.get(Appointment, appointment_id)

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    return appointment


@router.patch("/{appointment_id}")
def update_appointment(
    appointment_id: int,
    data: AppointmentUpdate,
    session: SessionDep,
    current_user: User = Depends(get_current_manager_user)
):
    appointment = session.get(Appointment, appointment_id)

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    update_data = data.model_dump(exclude_unset=True)

    if "doctor_id" in update_data:
        if not session.get(Doctor, update_data["doctor_id"]):
            raise HTTPException(status_code=404, detail="Doctor not found")

    if "patient_id" in update_data:
        if not session.get(Patient, update_data["patient_id"]):
            raise HTTPException(status_code=404, detail="Patient not found")

    appointment.sqlmodel_update(update_data)

    session.add(appointment)
    session.commit()
    session.refresh(appointment)

    return appointment


@router.delete("/{appointment_id}")
def delete_appointment(appointment_id: int, session: SessionDep,
    current_user: User = Depends(get_current_admin_user)):
    appointment = session.get(Appointment, appointment_id)

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    session.delete(appointment)
    session.commit()

    return {"message": "Appointment deleted successfully"}
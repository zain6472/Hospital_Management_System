
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select

from database import SessionDep
from models.patients import Patient
from models.users import User
from schemas.patients import PatientUpdate

from auth import get_current_admin_user, get_current_manager_user
router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/")
def create_patient(
    patient: Patient,
    session: SessionDep,
    current_user: User = Depends(get_current_manager_user)
):
    session.add(patient)
    session.commit()
    session.refresh(patient)
    return patient


@router.get("/")
def get_patients(
    session: SessionDep,
    current_user: User = Depends(get_current_manager_user)
):
    patients = session.exec(select(Patient)).all()
    return patients


@router.get("/{patient_id}")
def get_patient(
    patient_id: int,
    session: SessionDep,
    current_user: User = Depends(get_current_manager_user)
):
    patient = session.get(Patient, patient_id)

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return patient


@router.patch("/{patient_id}")
def update_patient(
    patient_id: int,
    data: PatientUpdate,
    session: SessionDep,
    current_user: User = Depends(get_current_manager_user)
):
    patient = session.get(Patient, patient_id)

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.sqlmodel_update(data.model_dump(exclude_unset=True))

    session.add(patient)
    session.commit()
    session.refresh(patient)
    return patient


@router.delete("/{patient_id}")
def delete_patient(
    patient_id: int,
    session: SessionDep,
    current_user: User = Depends(get_current_admin_user)
):
    patient = session.get(Patient, patient_id)

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    session.delete(patient)
    session.commit()
    return {"message": "Patient deleted successfully"}

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from database import SessionDep
from models.users import User
from auth import get_current_admin_user, get_current_manager_user
from models.appointments import Appointment
from models.bills import Bill
from schemas.bills import BillUpdate

router = APIRouter(prefix="/bills",tags=["Bills"])


@router.post("/")
def create_bill(bill: Bill, session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):

    appointment = session.get(Appointment, bill.appointment_id)

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    session.add(bill)
    session.commit()
    session.refresh(bill)

    return bill


@router.get("/")
def get_bills(session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):
    bills = session.exec(select(Bill)).all()
    return bills


@router.get("/{bill_id}")
def get_bill(bill_id: int, session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):
    bill = session.get(Bill, bill_id)

    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")

    return bill


@router.patch("/{bill_id}")
def update_bill(bill_id: int, data: BillUpdate, session: SessionDep,
    current_user: User = Depends(get_current_manager_user)):
    bill = session.get(Bill, bill_id)

    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")

    update_data = data.model_dump(exclude_unset=True)

    if "appointment_id" in update_data:
        appointment = session.get(Appointment, update_data["appointment_id"])

        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found")

    bill.sqlmodel_update(update_data)

    session.add(bill)
    session.commit()
    session.refresh(bill)

    return bill


@router.delete("/{bill_id}")
def delete_bill(bill_id: int, session: SessionDep,
    current_user: User = Depends(get_current_admin_user)):
    bill = session.get(Bill, bill_id)

    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")

    session.delete(bill)
    session.commit()

    return {"message": "Bill deleted successfully"}
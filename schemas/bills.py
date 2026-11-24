from datetime import datetime
from sqlmodel import SQLModel

class BillUpdate(SQLModel):
    appointment_id: int | None = None
    amount: float | None = None
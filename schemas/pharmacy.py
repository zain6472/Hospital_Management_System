from datetime import datetime
from sqlmodel import SQLModel

class PharmacyUpdate(SQLModel):
    medicine_name: str | None = None
    price: float | None = None
    quantity: int | None = None
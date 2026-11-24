from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class Pharmacy(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    medicine_name: str
    price: float
    quantity: int
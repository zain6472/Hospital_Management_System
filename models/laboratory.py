from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship



class Laboratory(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    test_name: str
    test_date: str
    result: str | None = None

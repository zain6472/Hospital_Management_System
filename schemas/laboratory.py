from datetime import datetime
from sqlmodel import SQLModel

class LaboratoryUpdate(SQLModel):
    patient_id: int | None = None
    test_name: str | None = None
    test_date: str | None = None
    result: str | None = None
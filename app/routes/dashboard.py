from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.user import User
from app.models.doctor import Doctor
from app.models.appointment import Appointment
from app.models.medical_record import MedicalRecord
from app.auth.dependencies import require_admin

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/")
def dashboard(
    db: Session = Depends(get_db),
    current_user = Depends(require_admin)
):
    return {
        "total_patients":
            db.query(User).count(),

        "total_doctors":
            db.query(Doctor).count(),

        "total_appointments":
            db.query(Appointment).count(),

        "total_medical_records":
            db.query(MedicalRecord).count()
    }
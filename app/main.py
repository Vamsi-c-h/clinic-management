from fastapi import FastAPI

from app.database import engine

from app.models.user import User
from app.models.doctor import Doctor

from app.routes.auth import router as auth_router
from app.routes.doctor import router as doctor_router

from app.models.appointment import Appointment
from app.routes.appointment import router as appointment_router

from app.models.medical_record import MedicalRecord
from app.routes.medical_record import router as medical_record_router

from app.routes.dashboard import router as dashboard_router

from fastapi.middleware.cors import CORSMiddleware

User.metadata.create_all(bind=engine)
Doctor.metadata.create_all(bind=engine)
Appointment.metadata.create_all(bind=engine)
MedicalRecord.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(doctor_router)
app.include_router(appointment_router)
app.include_router(medical_record_router)
app.include_router(dashboard_router)

@app.get("/")
def root():
    return {
        "message": "Clinic Appointment Management API Running"
    }
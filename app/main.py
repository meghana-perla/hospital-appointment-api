from fastapi import FastAPI

from app.routers import appointments, doctors, patients

app = FastAPI(
    title="Hospital Appointment Management API",
    version="1.0.0",
    description="FastAPI service for patients, doctors, and appointments.",
)

app.include_router(patients.router)
app.include_router(doctors.router)
app.include_router(appointments.router)

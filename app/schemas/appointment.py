from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class AppointmentCreate(BaseModel):
    patient_id: int = Field(gt=0)
    doctor_id: int = Field(gt=0)
    appointment_start: datetime
    appointment_end: datetime

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.appointment_end <= self.appointment_start:
            raise ValueError("appointment_end must be after appointment_start")
        return self


class AppointmentResponse(AppointmentCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

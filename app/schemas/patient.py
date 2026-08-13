from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PatientCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(min_length=1, max_length=30)


class PatientResponse(PatientCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

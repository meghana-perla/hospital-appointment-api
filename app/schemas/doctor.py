from pydantic import BaseModel, ConfigDict, Field


class DoctorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    specialization: str = Field(min_length=1, max_length=100)


class DoctorResponse(DoctorCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

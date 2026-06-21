from pydantic import BaseModel


class DoctorCreate(BaseModel):
    name: str
    specialization: str
    experience: int
    available_days: str
    available_time: str


class DoctorResponse(BaseModel):
    id: int
    name: str
    specialization: str
    experience: int
    available_days: str
    available_time: str

    class Config:
        from_attributes = True
from sqlalchemy import Column, Integer, String

from app.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    specialization = Column(
        String,
        nullable=False
    )

    experience = Column(
        Integer,
        nullable=False
    )

    available_days = Column(
        String,
        nullable=False
    )

    available_time = Column(
        String,
        nullable=False
    )
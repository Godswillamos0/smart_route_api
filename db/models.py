import uuid
from enum import Enum
from sqlalchemy import (
    Column, String, Numeric, DateTime, func, Boolean, ForeignKey
)
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.orm import relationship
from .database import Base

# Enums
class Status(Enum):
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


# User
class Journey(Base):
    __tablename__ = "journeys"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    origin_longitude = Column(Numeric(10, 7), nullable=False)
    origin_latitude = Column(Numeric(10, 7), nullable=False)
    origin_name = Column(String, nullable=False)
    destination_longitude = Column(Numeric(10, 7), nullable=False)
    destination_latitude = Column(Numeric(10, 7), nullable=False)
    destination_name = Column(String, nullable=False)
    distance_km = Column(Numeric(10, 2), nullable=False)
    start_time = Column(DateTime, default=func.now())
    end_time = Column(DateTime, nullable=True)
    status = Column(SqlEnum(Status), nullable=False, default=Status.ONGOING)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    anomalies = relationship("AnomalyReport", back_populates="journey", cascade="all, delete-orphan")


class AnomalyReport(Base):
    __tablename__ = "anomaly_reports"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    journey_id = Column(String(36), ForeignKey("journeys.id"), nullable=False)
    location_longitude = Column(Numeric(10, 7), nullable=False)
    location_latitude = Column(Numeric(10, 7), nullable=False)
    location_name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    timestamp = Column(DateTime, default=func.now())
    status = Column(String, nullable=False, default="REPORTED")

    journey = relationship("Journey", back_populates="anomalies")
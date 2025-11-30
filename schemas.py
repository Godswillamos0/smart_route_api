from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import datetime
from enum import Enum

        
class Location(BaseModel):
    longitude: float
    latitude: float
    location_name: str
    
class Status(Enum):
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
        
class CreateJourneyRequest(BaseModel):
    id: str
    origin: Location
    destination: Location
    distance_km: float
    start_time: datetime = datetime.utcnow()
    end_time: Optional[datetime] = None
    status: Status = Field(default=Status.ONGOING)
    
    model_config : dict = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "string",
                    "origin": {
                        "longitude": 0.0,
                        "latitude": 0.0,
                        "location_name": "string"
                    },
                    "destination": {
                        "longitude": 0.0,
                        "latitude": 0.0,
                        "location_name": "string"
                    },
                    "distance_km": 10.5,
                    "start_time": "2024-01-01T00:00:00Z",
                    "end_time": "2024-01-01T01:00:00Z",
                    "status": "ONGOING"
                }
            ]
        }
    }
    

    
    
class UpdateJourneyStatusRequest(BaseModel):
    journey_id: str
    status: Optional[Status] = None
    end_time: Optional[datetime] = None
    


class AnomalyReportRequest(BaseModel):
    journey_id: str
    location: Location
    description: str = Field(..., description="Description of the anomaly encountered during the journey", 
                             example="Flat tire at location X",
                             min_length=10,
                             max_length=500)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    status: str = Field(default="REPORTED")


class AnomalyReportResponse(BaseModel):
    report_id: str
    journey_id: str
    user_id: str
    description: str
    reported_at: datetime
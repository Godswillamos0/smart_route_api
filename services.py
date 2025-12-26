from fastapi import APIRouter, status, Query, Path, HTTPException
from schemas import (
    CreateJourneyRequest,
    UpdateJourneyStatusRequest,
    AnomalyReportRequest,
    AnomalyReportResponse
)
from db.models import Journey, AnomalyReport
from db.dependencies import db_dependency

router = APIRouter(
    prefix="/journey",
    tags=["journey"]
)

async def create_journey(journey_request: CreateJourneyRequest,
                         db: db_dependency):
    # Implementation for creating a journey
    journey_instance = Journey(
        # populate fields from journey_request
        origin_longitude=journey_request.origin.longitude,
        origin_latitude=journey_request.origin.latitude,
        origin_name=journey_request.origin.location_name,
        destination_longitude=journey_request.destination.longitude,
        destination_latitude=journey_request.destination.latitude,
        destination_name=journey_request.destination.location_name,
        distance_km=journey_request.distance_km,
        start_time=journey_request.start_time,
        end_time=journey_request.end_time,
        status=journey_request.status.value,
    )
    db.add(journey_instance)
    db.commit()
    return {
        "message": "Journey created successfully", 
        "journey_id": journey_instance.id
        }
    
async def report_anomaly(anomaly_request: AnomalyReportRequest,
                         db:db_dependency):
    # Implementation for reporting an anomaly
    anomaly_instance = AnomalyReport(
        journey_id=anomaly_request.journey_id,
        location_longitude=anomaly_request.location.longitude,
        location_latitude=anomaly_request.location.latitude,
        location_name=anomaly_request.location.location_name,
        description=anomaly_request.description,
        timestamp=anomaly_request.timestamp,
        status=anomaly_request.status,
    )
    db.add(anomaly_instance)
    db.commit()
    return {
        "message": "Anomaly reported successfully", 
        "report_id": anomaly_instance.id
        }
    

async def update_journey_status(request: UpdateJourneyStatusRequest,
                                db:db_dependency,
                                journey_id: str = Path(..., description="The ID of the journey to update")):
    # Implementation for updating journey status
    journey = db.query(Journey).filter(Journey.id == journey_id).first()
    if not journey:
        raise HTTPException(status_code=404, detail="Journey not found")
    # Update journey status logic here
    journey = Journey(
        id=journey_id,
        status=request.status or journey.status,
        end_time=request.end_time or journey.end_time,
    )
    
    db.commit()
    db.refresh(journey)
    
    return {
        "message": "Journey status updated successfully", 
        "journey_id": journey.id
        }
    
    
async def get_anomalies(db:db_dependency):
    # Implementation for retrieving anomalies for a journey
    anomalies = db.query(AnomalyReport).all()
    return anomalies
    
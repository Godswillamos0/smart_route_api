from fastapi import FastAPI, status, Query, Path, HTTPException
from db import models, database
from schemas import (
    CreateJourneyRequest,
    AnomalyReportRequest,
    AnomalyReportResponse
)
from services import (
    create_journey,
    report_anomaly,
    update_journey_status,
    get_anomalies
)
from db.dependencies import db_dependency


# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Smart Route API",
    description="API for managing journeys and reporting anomalies",
    version="1.0.0"
)

app.post("/journey", status_code=status.HTTP_201_CREATED)(create_journey)

app.post("/anomaly", status_code=status.HTTP_201_CREATED)(report_anomaly)

app.put("/journey/{journey_id}", status_code=status.HTTP_200_OK)(update_journey_status)

app.get("/anomalies", status_code=status.HTTP_200_OK)(get_anomalies)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    
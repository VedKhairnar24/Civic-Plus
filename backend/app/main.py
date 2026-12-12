from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="An Intelligent Civic Issue Reporting and Public Grievance Management System",
    version="1.0.0",
    debug=settings.DEBUG,
)


@app.get("/")
def root():
    return {
        "message": "Welcome to CivicPulse AI API",
        "status": "running",
        "environment": settings.APP_ENV,
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }

from fastapi import FastAPI

app = FastAPI(
    title="CivicPulse AI API",
    description="An Intelligent Civic Issue Reporting and Public Grievance Management System",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to CivicPulse AI API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "CivicPulse AI",
    }

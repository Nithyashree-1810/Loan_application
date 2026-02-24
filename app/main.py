from fastapi import FastAPI
from app.controllers.loan_controller import router as loan_router
from app.middleware.cors import add_cors_middleware
from app.core.config import engine
from app.models.loan_model import Base

app = FastAPI(title="Loan Application API")

# Create tables
Base.metadata.create_all(bind=engine)

# Middleware
add_cors_middleware(app)

# Routes
app.include_router(loan_router)


@app.get("/")
def root():
    return {"message": "Loan Application API is running"}
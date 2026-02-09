"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
from src.config import settings
from src.middleware.error_handler import (
    validation_exception_handler,
    database_exception_handler,
    generic_exception_handler
)
from src.api import auth, todos

# Create FastAPI application
app = FastAPI(
    title="Evolution of Todo API",
    description="RESTful API for todo management with user authentication",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
origins = settings.CORS_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handlers
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(SQLAlchemyError, database_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Register routers
app.include_router(auth.router)
app.include_router(todos.router)


@app.get("/")
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "Evolution of Todo API - Phase II",
        "version": "2.0.0",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

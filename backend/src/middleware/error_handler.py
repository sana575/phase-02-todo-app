"""Error handling middleware for structured error responses."""
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
from typing import Union


class ErrorResponse:
    """Structured error response format."""

    def __init__(self, error: str, message: str, details: Union[dict, None] = None):
        self.error = error
        self.message = message
        self.details = details

    def to_dict(self):
        response = {
            "error": self.error,
            "message": self.message
        }
        if self.details:
            response["details"] = self.details
        return response


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors (400 Bad Request)."""
    error_response = ErrorResponse(
        error="VALIDATION_ERROR",
        message="Invalid input provided",
        details={"errors": exc.errors()}
    )
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=error_response.to_dict()
    )


async def database_exception_handler(request: Request, exc: SQLAlchemyError):
    """Handle database errors (500 Internal Server Error)."""
    error_response = ErrorResponse(
        error="DATABASE_ERROR",
        message="A database error occurred"
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_response.to_dict()
    )


async def generic_exception_handler(request: Request, exc: Exception):
    """Handle generic exceptions (500 Internal Server Error)."""
    error_response = ErrorResponse(
        error="INTERNAL_ERROR",
        message="An unexpected error occurred"
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_response.to_dict()
    )


def create_error_response(
    error_code: str,
    message: str,
    status_code: int,
    details: Union[dict, None] = None
) -> JSONResponse:
    """Create a standardized error response."""
    error_response = ErrorResponse(error_code, message, details)
    return JSONResponse(
        status_code=status_code,
        content=error_response.to_dict()
    )

from fastapi import Request, status
from fastapi.responses import JSONResponse


class AppException(Exception):
    """Base exception for all application-level errors."""
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail


async def app_exception_handler(request: Request, exc: AppException):
    """Global handler for AppException."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
    )


async def global_exception_handler(request: Request, exc: Exception):
    """Global handler for unhandled exceptions."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "An unexpected error occurred. Please try again later."},
    )

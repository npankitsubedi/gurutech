import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from httpx import ConnectError

logger = logging.getLogger(__name__)


class APIError(Exception):
    """Custom API exception that converts to a proper HTTP response."""

    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail


def register_error_handlers(app: FastAPI):
    """Register global exception handlers for consistent error responses."""

    @app.exception_handler(APIError)
    async def api_error_handler(request: Request, exc: APIError):
        """Handle custom APIError exceptions and convert to proper HTTP responses."""
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail, "status_code": exc.status_code},
        )

    @app.exception_handler(ConnectError)
    async def backend_unavailable_handler(request: Request, exc: ConnectError):
        """Handle connection errors when Backend or Chatbot is unavailable."""
        return JSONResponse(
            status_code=503,
            content={
                "error": "Service temporarily unavailable",
                "status_code": 503,
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        """Handle Pydantic validation errors with structured error details."""
        errors = exc.errors()
        detail = "; ".join(
            f"{'.'.join(str(loc) for loc in e['loc'][1:])}: {e['msg']}"
            for e in errors
        )
        return JSONResponse(
            status_code=422,
            content={"error": detail, "status_code": 422},
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        """Catch all unhandled exceptions and return a sanitized 500 response.

        Logs the actual error details for debugging but returns a generic
        message to the client to avoid leaking internal information.
        """
        logger.error(
            "Unhandled exception on %s %s: %s",
            request.method,
            request.url.path,
            str(exc),
            exc_info=True,
        )
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal server error",
                "status_code": 500,
            },
        )

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from httpx import ConnectError


class APIError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail


def register_error_handlers(app: FastAPI):
    @app.exception_handler(APIError)
    async def api_error_handler(request: Request, exc: APIError):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail, "status_code": exc.status_code},
        )

    @app.exception_handler(ConnectError)
    async def backend_unavailable_handler(request: Request, exc: ConnectError):
        return JSONResponse(
            status_code=503,
            content={"error": "Backend service unavailable", "status_code": 503},
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        errors = exc.errors()
        detail = "; ".join(
            f"{'.'.join(str(loc) for loc in e['loc'][1:])}: {e['msg']}"
            for e in errors
        )
        return JSONResponse(
            status_code=422,
            content={"error": detail, "status_code": 422},
        )

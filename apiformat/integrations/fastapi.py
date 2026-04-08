from fastapi.responses import JSONResponse
from apiformat.core import success, error

def success_response(data=None, message="Success", status_code=200):
    """Return FastAPI JSONResponse with standardized format."""
    return JSONResponse(success(data, message), status_code=status_code)

def error_response(message="Error", status_code=400, data=None):
    """Return FastAPI JSONResponse with standardized error format."""
    return JSONResponse(error(message, data), status_code=status_code)

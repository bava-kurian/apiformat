from typing import Any, Optional, Dict

def success(
    data: Any = None,
    message: str = "Success",
    meta: Optional[Dict] = None
) -> Dict[str, Any]:
    """Return a standardized success response."""
    return {
        "status": "success",
        "message": message,
        "data": data,
        "meta": meta or {},
    }

def error(
    message: str = "Error",
    data: Any = None,
    meta: Optional[Dict] = None
) -> Dict[str, Any]:
    """Return a standardized error response."""
    return {
        "status": "error",
        "message": message,
        "data": data,
        "meta": meta or {},
    }

class APIResponse:
    """Encapsulates a standardized API response."""
    
    def __init__(
        self,
        status: str,
        message: str = "",
        data: Any = None,
        meta: Optional[Dict] = None
    ):
        self.status = status
        self.message = message
        self.data = data
        self.meta = meta or {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary representation."""
        return {
            "status": self.status,
            "message": self.message,
            "data": self.data,
            "meta": self.meta,
        }

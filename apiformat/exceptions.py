from typing import Any

class APIException(Exception):
    """Base exception for API errors."""
    
    def __init__(self, message: str, status_code: int = 400, data: Any = None):
        self.message = message
        self.status_code = status_code
        self.data = data
        super().__init__(self.message)

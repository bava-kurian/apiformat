from django.http import JsonResponse
from apiformat.core import success, error

def success_response(data=None, message="Success", status=200):
    """Return Django JsonResponse with standardized format."""
    return JsonResponse(success(data, message), status=status)

def error_response(message="Error", status=400, data=None):
    """Return Django JsonResponse with standardized error format."""
    return JsonResponse(error(message, data), status=status)

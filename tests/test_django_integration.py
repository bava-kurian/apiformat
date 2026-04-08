from unittest.mock import patch
from apiformat.integrations.django import success_response, error_response

@patch('apiformat.integrations.django.JsonResponse')
def test_django_success_response(mock_json_response):
    success_response(data={"user": "test"}, message="Saved", status=201)
    mock_json_response.assert_called_once_with({
        "status": "success",
        "message": "Saved",
        "data": {"user": "test"},
        "meta": {}
    }, status=201)
    

@patch('apiformat.integrations.django.JsonResponse')
def test_django_error_response(mock_json_response):
    error_response(message="Invalid", status=403, data={"field": "name"})
    
    mock_json_response.assert_called_once_with({
        "status": "error",
        "message": "Invalid",
        "data": {"field": "name"},
        "meta": {}
    }, status=403)

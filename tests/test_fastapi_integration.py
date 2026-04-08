from unittest.mock import patch
from apiformat.integrations.fastapi import success_response, error_response

@patch('apiformat.integrations.fastapi.JSONResponse')
def test_fastapi_success_response(mock_json_response):
    success_response(data=[1], message="Fetched", status_code=200)
    
    mock_json_response.assert_called_once_with({
        "status": "success",
        "message": "Fetched",
        "data": [1],
        "meta": {}
    }, status_code=200)

@patch('apiformat.integrations.fastapi.JSONResponse')
def test_fastapi_error_response(mock_json_response):
    error_response(message="Missing parameters", status_code=422, data={"param": "id"})
    
    mock_json_response.assert_called_once_with({
        "status": "error",
        "message": "Missing parameters",
        "data": {"param": "id"},
        "meta": {}
    }, status_code=422)

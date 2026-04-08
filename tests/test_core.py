import pytest
from apiformat.core import success, error, APIResponse

def test_success_default():
    result = success()
    assert result == {
        "status": "success",
        "message": "Success",
        "data": None,
        "meta": {}
    }

def test_success_custom():
    result = success(data=[1, 2], message="OK", meta={"page": 1})
    assert result == {
        "status": "success",
        "message": "OK",
        "data": [1, 2],
        "meta": {"page": 1}
    }

def test_error_default():
    result = error()
    assert result == {
        "status": "error",
        "message": "Error",
        "data": None,
        "meta": {}
    }

def test_error_custom():
    result = error(message="Not found", data={"id": 1}, meta={"code": 404})
    assert result == {
        "status": "error",
        "message": "Not found",
        "data": {"id": 1},
        "meta": {"code": 404}
    }

def test_apiresponse_default():
    response = APIResponse(status="success")
    assert response.to_dict() == {
        "status": "success",
        "message": "",
        "data": None,
        "meta": {}
    }

def test_apiresponse_custom():
    response = APIResponse(status="error", message="Failed", data="X", meta={"k": "v"})
    assert response.to_dict() == {
        "status": "error",
        "message": "Failed",
        "data": "X",
        "meta": {"k": "v"}
    }

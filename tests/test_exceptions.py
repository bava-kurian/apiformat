import pytest
from apiformat.exceptions import APIException

def test_api_exception_default():
    exc = APIException(message="Something went wrong")
    assert exc.message == "Something went wrong"
    assert exc.status_code == 400
    assert exc.data is None
    assert str(exc) == "Something went wrong"

def test_api_exception_custom():
    exc = APIException(message="Not found", status_code=404, data={"id": 5})
    assert exc.message == "Not found"
    assert exc.status_code == 404
    assert exc.data == {"id": 5}
    assert str(exc) == "Not found"

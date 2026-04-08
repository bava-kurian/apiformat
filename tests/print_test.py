import json
from apiformat import success, error, APIResponse
from apiformat.exceptions import APIException

print("--- Testing apiformat Package ---")

# 1. Success Response
print("\n1. success() function:")
success_dict = success(
    message="Fetched user profile", 
    data={"id": 42, "username": "jane_doe"}, 
    meta={"requested_by": "admin"}
)
print(json.dumps(success_dict, indent=2))

# 2. Error Response
print("\n2. error() function:")
error_dict = error(
    message="Resource not found", 
    data={"missing_field": "profile_id"}
)
print(json.dumps(error_dict, indent=2))

# 3. APIResponse Class
print("\n3. APIResponse class:")
response_obj = APIResponse(
    status="success", 
    message="Action completed via class", 
    data=["item1", "item2"]
)
print(json.dumps(response_obj.to_dict(), indent=2))

# 4. APIException Class
print("\n4. APIException class:")
try:
    raise APIException(message="Invalid permissions", status_code=403, data={"user_role": "guest"})
except APIException as e:
    print(f"Caught Exception: {str(e)}")
    print(f"Status Code: {e.status_code}")
    error_from_exception = error(message=e.message, data=e.data)
    print("Formatted into response:")
    print(json.dumps(error_from_exception, indent=2))


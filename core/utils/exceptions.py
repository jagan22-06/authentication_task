from rest_framework.exceptions import APIException
from rest_framework.views import exception_handler
from rest_framework import status


def custom_exception_handler(exc, context):

    response = exception_handler(exc, context)

    if response is not None:

        custom_error_response = {
            "success": False,
            "message": "Something Went Wrong",
            "status_code": response.status_code,
            "errors": response.data
        }

        # checking error status code
        if response.status_code == status.HTTP_400_BAD_REQUEST:
            custom_error_response["message"] = "Validation Error"

        if response.status_code == status.HTTP_401_UNAUTHORIZED:
            custom_error_response["message"] = "Authentication Failed"

        if response.status_code == status.HTTP_403_FORBIDDEN:
            custom_error_response["message"] = "Access Denied"

        if response.status_code == status.HTTP_404_NOT_FOUND:
            custom_error_response["message"] = "Data Not Found"

        if response.status_code == status.HTTP_409_CONFLICT:
            custom_error_response["message"] = "Data Already exist"

        if response.status_code >= 500:
            custom_error_response["message"] = "Internal Server Error"

        response.data = custom_error_response

    return response


class ConflictException(APIException):
    status_code = 409
    default_detail = "Conflict"
    default_code = "conflict"
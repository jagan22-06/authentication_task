from rest_framework.response import Response


def success_response(*, message="success", status_code=200, data=None):

    return Response(
        {
            "success": True,
            "message": message,
            "status_code": status_code,
            "data": data
        }
    )
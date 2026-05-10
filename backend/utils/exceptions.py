from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        custom_response_data = {
            'code': response.status_code,
            'msg': 'error',
            'errors': response.detail if hasattr(response, 'detail') else str(exc)
        }
        response.data = custom_response_data

    return response


class APIException(Exception):
    def __init__(self, code=400, msg='error', status_code=status.HTTP_400_BAD_REQUEST):
        self.code = code
        self.msg = msg
        self.status_code = status_code
        super().__init__(msg)

    def to_response(self):
        return Response({
            'code': self.code,
            'msg': self.msg
        }, status=self.status_code)

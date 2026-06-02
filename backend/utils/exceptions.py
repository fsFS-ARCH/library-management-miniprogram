from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed, NotAuthenticated


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        status_code = response.status_code
        if isinstance(exc, (AuthenticationFailed, NotAuthenticated)):
            status_code = status.HTTP_401_UNAUTHORIZED
            response.status_code = status_code

        custom_response_data = {
            'code': status_code,
            'msg': 'error',
            'errors': str(exc.detail) if hasattr(exc, 'detail') else str(exc)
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

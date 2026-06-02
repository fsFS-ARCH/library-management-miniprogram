import jwt
from datetime import datetime, timedelta
from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import User


class JWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        try:
            prefix, token = auth_header.split(' ')
            if prefix.lower() != 'bearer':
                return None
        except ValueError:
            return None

        try:
            payload = jwt.decode(token, settings.JWT_SECRET, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('Token已过期')
        except jwt.InvalidTokenError:
            raise AuthenticationFailed('Token无效')

        try:
            user = User.objects.get(id=payload['user_id'])
        except User.DoesNotExist:
            raise AuthenticationFailed('用户不存在')

        if not user.is_active:
            raise AuthenticationFailed('用户已被禁用')

        return (user, token)


def generate_token(user):
    payload = {
        'user_id': user.id,
        'username': user.username,
        'role': user.role,
        'exp': datetime.utcnow() + timedelta(days=settings.JWT_EXPIRE_DAYS),
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm='HS256')
    return token


JWT_REFRESH_WINDOW_HOURS = 24


def refresh_token(old_token):
    try:
        payload = jwt.decode(old_token, settings.JWT_SECRET, algorithms=['HS256'], options={"verify_exp": False})
    except jwt.InvalidTokenError:
        return None

    exp = payload.get('exp')
    if exp:
        expired_at = datetime.utcfromtimestamp(exp)
        if datetime.utcnow() - expired_at > timedelta(hours=JWT_REFRESH_WINDOW_HOURS):
            return None

    try:
        user = User.objects.get(id=payload['user_id'])
    except User.DoesNotExist:
        return None

    if not user.is_active:
        return None

    return generate_token(user)


def get_user_from_token(token):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=['HS256'])
        user = User.objects.get(id=payload['user_id'])
        return user
    except Exception:
        return None

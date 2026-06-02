from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.throttling import AnonRateThrottle
from django.contrib.auth import authenticate
from django.core.cache import cache
import re
import random
import hmac

from .models import User, UserProfile, BorrowingLimit
from .serializers import (
    UserSerializer, UserListSerializer, ChangePasswordSerializer,
    WechatLoginSerializer, SMSSendSerializer, SMSVerifySerializer,
    BorrowingLimitSerializer
)
from .utils import generate_token, refresh_token

SMS_CACHE_PREFIX = 'sms_code:'
SMS_EXPIRE_SECONDS = 300


class AuthViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    @action(detail=False, methods=['post'], throttle_classes=[AnonRateThrottle])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'code': 400, 'msg': '用户名和密码不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.filter(student_id=username).first()
        if user:
            username = user.username

        user = authenticate(username=username, password=password)
        if not user:
            return Response({'code': 401, 'msg': '用户名或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
            return Response({'code': 403, 'msg': '账号已被禁用'}, status=status.HTTP_403_FORBIDDEN)

        if user.status != 1:
            return Response({'code': 403, 'msg': '账号已被禁用'}, status=status.HTTP_403_FORBIDDEN)

        token = generate_token(user)
        user_data = UserSerializer(user).data
        return Response({
            'code': 200,
            'msg': '登录成功',
            'data': {
                'token': token,
                'user': user_data
            }
        })

    @action(detail=False, methods=['post'], throttle_classes=[AnonRateThrottle])
    def send_sms(self, request):
        serializer = SMSSendSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '手机号格式错误'}, status=status.HTTP_400_BAD_REQUEST)

        phone = serializer.validated_data['phone']
        cache_key = SMS_CACHE_PREFIX + phone

        last_sent = cache.get(cache_key + '_ts')
        if last_sent:
            return Response({'code': 429, 'msg': '发送太频繁，请60秒后重试'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

        code = str(random.randint(1000, 9999))
        cache.set(cache_key, code, SMS_EXPIRE_SECONDS)
        cache.set(cache_key + '_ts', True, 60)

        import logging
        from django.conf import settings
        logger = logging.getLogger(__name__)
        logger.info(f"[SMS] 验证码已发送至手机号 {phone[:3]}****{phone[-4:]}")

        response_data = {'expires_in': SMS_EXPIRE_SECONDS}
        if settings.DEBUG:
            response_data['code_preview'] = code

        return Response({'code': 200, 'msg': '验证码已发送', 'data': response_data})

    @action(detail=False, methods=['post'], throttle_classes=[AnonRateThrottle])
    def sms_login(self, request):
        phone = request.data.get('phone')
        code = request.data.get('code')

        if not phone or not code:
            return Response({'code': 400, 'msg': '手机号和验证码不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        cache_key = SMS_CACHE_PREFIX + phone
        cached_code = cache.get(cache_key)

        if not cached_code:
            return Response({'code': 400, 'msg': '验证码已过期，请重新获取'}, status=status.HTTP_400_BAD_REQUEST)

        if not hmac.compare_digest(str(cached_code), str(code)):
            return Response({'code': 400, 'msg': '验证码错误'}, status=status.HTTP_400_BAD_REQUEST)

        cache.delete(cache_key)

        user = User.objects.filter(phone=phone).first()
        if not user:
            user = User.objects.create_user(
                username=f'phone_{phone}',
                password=None,
                phone=phone,
                real_name=f'用户{phone[-4:]}',
                role='student'
            )

        if not user.is_active or user.status != 1:
            return Response({'code': 403, 'msg': '账号已被禁用'}, status=status.HTTP_403_FORBIDDEN)

        token = generate_token(user)
        user_data = UserSerializer(user).data
        is_new = not user.student_id

        return Response({
            'code': 200,
            'msg': '登录成功',
            'data': {
                'token': token,
                'user': user_data,
                'is_new_user': is_new
            }
        })

    @action(detail=False, methods=['post'], throttle_classes=[AnonRateThrottle])
    def wechat_login(self, request):
        serializer = WechatLoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        code = serializer.validated_data['code']
        encrypted_data = serializer.validated_data.get('encrypted_data')
        iv = serializer.validated_data.get('iv')

        from django.conf import settings
        import requests as http_requests
        appid = settings.WECHAT_APPID
        secret = settings.WECHAT_SECRET

        if not appid or not secret:
            return Response({'code': 500, 'msg': '微信配置未完成'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        url = 'https://api.weixin.qq.com/sns/jscode2session'
        params = {
            'appid': appid,
            'secret': secret,
            'js_code': code,
            'grant_type': 'authorization_code',
        }

        try:
            response = http_requests.get(url, params=params, timeout=10)
            data = response.json()
        except Exception:
            return Response({'code': 500, 'msg': '微信服务请求失败'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        openid = data.get('openid')
        session_key = data.get('session_key')
        if not openid:
            errcode = data.get('errcode', '')
            return Response({'code': 400, 'msg': f'微信授权失败({errcode})'}, status=status.HTTP_400_BAD_REQUEST)

        if session_key:
            cache.set(f'wx_session:{openid}', session_key, 7200)

        phone = None
        if encrypted_data and iv and session_key:
            try:
                from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
                from cryptography.hazmat.backends import default_backend
                import base64
                import json as json_mod

                aes_key = base64.b64decode(session_key)
                aes_iv = base64.b64decode(iv)
                enc_data = base64.b64decode(encrypted_data)

                cipher = Cipher(algorithms.AES(aes_key), modes.CBC(aes_iv), backend=default_backend())
                decryptor = cipher.decryptor()
                decrypted = decryptor.update(enc_data) + decryptor.finalize()

                pad_len = decrypted[-1]
                decrypted = decrypted[:-pad_len]
                phone_info = json_mod.loads(decrypted)

                if phone_info.get('watermark', {}).get('appid') == appid:
                    phone = phone_info.get('phoneNumber')
            except Exception:
                pass

        user = User.objects.filter(openid=openid).first()
        is_new = False
        if not user:
            user = User.objects.create_user(
                username=f'wx_{openid[:16]}',
                password=None,
                openid=openid,
                real_name=f'微信用户{openid[-4:]}',
                role='student'
            )
            if phone:
                user.phone = phone
                user.save(update_fields=['phone'])
            is_new = True
        elif phone and not user.phone:
            user.phone = phone
            user.save(update_fields=['phone'])

        if not user.is_active or user.status != 1:
            return Response({'code': 403, 'msg': '账号已被禁用'}, status=status.HTTP_403_FORBIDDEN)

        token = generate_token(user)
        user_data = UserSerializer(user).data
        is_new = is_new or not user.student_id

        return Response({
            'code': 200,
            'msg': '登录成功',
            'data': {
                'token': token,
                'user': user_data,
                'is_new_user': is_new
            }
        })

    @action(detail=False, methods=['post'], throttle_classes=[AnonRateThrottle])
    def register(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        phone = request.data.get('phone')
        real_name = request.data.get('real_name')
        role = request.data.get('role', 'student')
        student_id = request.data.get('student_id')

        if not all([username, password, real_name]):
            return Response({'code': 400, 'msg': '用户名、密码、真实姓名不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({'code': 400, 'msg': '用户名已存在'}, status=status.HTTP_400_BAD_REQUEST)

        if phone and User.objects.filter(phone=phone).exists():
            return Response({'code': 400, 'msg': '手机号已被注册'}, status=status.HTTP_400_BAD_REQUEST)

        if student_id and User.objects.filter(student_id=student_id).exists():
            return Response({'code': 400, 'msg': '学号/工号已被注册'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(
            username=username,
            password=password,
            phone=phone,
            real_name=real_name,
            role=role,
            student_id=student_id
        )

        token = generate_token(user)
        user_data = UserSerializer(user).data

        return Response({
            'code': 200,
            'msg': '注册成功',
            'data': {
                'token': token,
                'user': user_data
            }
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def logout(self, request):
        return Response({'code': 200, 'msg': '退出成功'})

    @action(detail=False, methods=['post'])
    def refresh_token(self, request):
        old_token = request.data.get('token')
        if not old_token:
            return Response({'code': 400, 'msg': 'Token不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        if old_token.startswith('Bearer '):
            old_token = old_token[7:]

        new_token = refresh_token(old_token)
        if not new_token:
            return Response({'code': 401, 'msg': 'Token无效，请重新登录'}, status=status.HTTP_401_UNAUTHORIZED)

        return Response({
            'code': 200,
            'msg': 'Token刷新成功',
            'data': {'token': new_token}
        })

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def change_password(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        user = request.user
        if not user.check_password(serializer.validated_data['old_password']):
            return Response({'code': 400, 'msg': '原密码错误'}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(serializer.validated_data['new_password'])
        user.save()

        return Response({'code': 200, 'msg': '密码修改成功'})


class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    def put(self, request):
        data = request.data.copy()
        data.pop('password', None)
        serializer = UserSerializer(request.user, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '更新成功', 'data': serializer.data})
        return Response({'code': 400, 'msg': '更新失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        users = User.objects.filter(is_superuser=False).order_by('-create_time')
        role = request.query_params.get('role')
        if role:
            users = users.filter(role=role)

        serializer = UserListSerializer(users, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    def retrieve(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({'code': 404, 'msg': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = UserSerializer(user)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=True, methods=['put'])
    def status(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({'code': 404, 'msg': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

        status_value = request.data.get('status')
        if status_value not in [0, 1]:
            return Response({'code': 400, 'msg': '状态值无效'}, status=status.HTTP_400_BAD_REQUEST)

        user.status = status_value
        user.save()
        return Response({'code': 200, 'msg': '状态修改成功'})

    @action(detail=True, methods=['put'])
    def role(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({'code': 404, 'msg': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

        role_value = request.data.get('role')
        if role_value not in ['student', 'teacher', 'admin']:
            return Response({'code': 400, 'msg': '角色值无效'}, status=status.HTTP_400_BAD_REQUEST)

        user.role = role_value
        user.save()
        return Response({'code': 200, 'msg': '角色修改成功'})


class BorrowingLimitViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        limits = BorrowingLimit.objects.all()
        serializer = BorrowingLimitSerializer(limits, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['post'])
    def set(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        role = request.data.get('role')
        max_borrow_count = request.data.get('max_borrow_count', 5)
        borrow_days = request.data.get('borrow_days', 15)
        renew_times = request.data.get('renew_times', 2)
        renew_extra_days = request.data.get('renew_extra_days', 7)

        limit, created = BorrowingLimit.objects.update_or_create(
            role=role,
            defaults={
                'max_borrow_count': max_borrow_count,
                'borrow_days': borrow_days,
                'renew_times': renew_times,
                'renew_extra_days': renew_extra_days
            }
        )

        serializer = BorrowingLimitSerializer(limit)
        return Response({'code': 200, 'msg': '设置成功', 'data': serializer.data})

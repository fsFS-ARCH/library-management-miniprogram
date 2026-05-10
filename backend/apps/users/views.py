from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from django.contrib.auth import authenticate
import re

from .models import User, UserProfile, BorrowingLimit
from .serializers import (
    UserSerializer, UserListSerializer, ChangePasswordSerializer,
    WechatLoginSerializer, SMSSendSerializer, SMSVerifySerializer,
    BorrowingLimitSerializer
)
from .utils import generate_token


class AuthViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    @action(detail=False, methods=['post'])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'code': 400, 'msg': '用户名和密码不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)
        if not user:
            return Response({'code': 401, 'msg': '用户名或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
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

    @action(detail=False, methods=['post'])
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
    def wechat_login(self, request):
        serializer = WechatLoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        code = serializer.validated_data['code']

        from django.conf import settings
        import requests
        appid = settings.WECHAT_APPID
        secret = settings.WECHAT_SECRET
        
        if not appid or not secret:
            return Response({'code': 500, 'msg': '微信配置未完成'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        url = f'https://api.weixin.qq.com/sns/jscode2session?appid={appid}&secret={secret}&js_code={code}&grant_type=authorization_code'

        try:
            response = requests.get(url)
            data = response.json()
        except:
            return Response({'code': 500, 'msg': '微信服务请求失败'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        openid = data.get('openid')
        if not openid:
            return Response({'code': 400, 'msg': '微信授权失败'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.filter(openid=openid).first()
        if not user:
            user = User.objects.create_user(
                username=f'wx_{openid[:16]}',
                password=None,
                openid=openid,
                role='student'
            )

        token = generate_token(user)
        user_data = UserSerializer(user).data

        return Response({
            'code': 200,
            'msg': '登录成功',
            'data': {
                'token': token,
                'user': user_data,
                'is_new_user': user.student_id is None
            }
        })

    @action(detail=False, methods=['post'])
    def send_sms(self, request):
        serializer = SMSSendSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '手机号格式错误'}, status=status.HTTP_400_BAD_REQUEST)

        import random
        phone = serializer.validated_data['phone']
        code = str(random.randint(1000, 9999))

        print(f"验证码: {code}")

        return Response({'code': 200, 'msg': '验证码已发送', 'data': {'expires_in': 60}})

    @action(detail=False, methods=['post'])
    def verify_sms(self, request):
        serializer = SMSVerifySerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        phone = serializer.validated_data['phone']
        code = serializer.validated_data['code']

        return Response({'code': 200, 'msg': '验证成功'})

    @action(detail=False, methods=['post'])
    def logout(self, request):
        return Response({'code': 200, 'msg': '退出成功'})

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
        serializer = UserSerializer(request.user, data=request.data, partial=True)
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

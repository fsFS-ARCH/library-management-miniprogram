from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Notification
from .serializers import NotificationSerializer
from apps.users.models import User


class NotificationViewSet(viewsets.ViewSet):
    permission_classes = []

    def list(self, request):
        if not request.user.is_authenticated:
            return Response({
                'code': 200,
                'msg': 'success',
                'data': {
                    'list': [],
                    'total': 0,
                    'page': 1,
                    'page_size': 20
                }
            })
        
        notifications = Notification.objects.filter(user=request.user).order_by('-send_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = NotificationSerializer(notifications[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': notifications.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=True, methods=['post'])
    def read(self, request, pk=None):
        if not request.user.is_authenticated:
            return Response({'code': 401, 'msg': '请先登录'}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            notification = Notification.objects.get(pk=pk, user=request.user)
        except Notification.DoesNotExist:
            return Response({'code': 404, 'msg': '通知不存在'}, status=status.HTTP_404_NOT_FOUND)

        notification.is_read = True
        notification.save()
        return Response({'code': 200, 'msg': '已标记为已读'})

    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        if not request.user.is_authenticated:
            return Response({'code': 200, 'msg': 'success', 'data': {'count': 0}})
        
        count = Notification.objects.filter(user=request.user, is_read=False).count()
        return Response({'code': 200, 'msg': 'success', 'data': {'count': count}})

    @action(detail=False, methods=['post'])
    def read_all(self, request):
        if not request.user.is_authenticated:
            return Response({'code': 401, 'msg': '请先登录'}, status=status.HTTP_401_UNAUTHORIZED)

        Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({'code': 200, 'msg': '已全部标记为已读'})

    @action(detail=False, methods=['post'])
    def broadcast(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        title = request.data.get('title')
        content = request.data.get('content')
        notification_type = request.data.get('type', 'system')
        user_ids = request.data.get('user_ids')

        if user_ids:
            users = User.objects.filter(id__in=user_ids)
        else:
            users = User.objects.filter(is_active=True)

        notifications = []
        for user in users:
            notifications.append(Notification(
                user=user,
                title=title,
                content=content,
                type=notification_type
            ))

        Notification.objects.bulk_create(notifications)

        return Response({'code': 200, 'msg': f'已发送{len(notifications)}条通知'})

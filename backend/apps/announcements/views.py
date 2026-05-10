from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Announcement
from .serializers import AnnouncementSerializer, AnnouncementCreateSerializer


class AnnouncementViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        announcements = Announcement.objects.all().order_by('-is_top', '-create_time')
        announcement_type = request.query_params.get('type')
        if announcement_type:
            announcements = announcements.filter(type=announcement_type)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = AnnouncementSerializer(announcements[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': announcements.count(),
                'page': page,
                'page_size': page_size
            }
        })

    def retrieve(self, request, pk=None):
        try:
            announcement = Announcement.objects.get(pk=pk)
        except Announcement.DoesNotExist:
            return Response({'code': 404, 'msg': '公告不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = AnnouncementSerializer(announcement)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    def create(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        serializer = AnnouncementCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(create_by=request.user)
            return Response({'code': 200, 'msg': '创建成功', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return Response({'code': 400, 'msg': '创建失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            announcement = Announcement.objects.get(pk=pk)
        except Announcement.DoesNotExist:
            return Response({'code': 404, 'msg': '公告不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = AnnouncementCreateSerializer(announcement, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '更新成功', 'data': serializer.data})
        return Response({'code': 400, 'msg': '更新失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            announcement = Announcement.objects.get(pk=pk)
        except Announcement.DoesNotExist:
            return Response({'code': 404, 'msg': '公告不存在'}, status=status.HTTP_404_NOT_FOUND)

        announcement.delete()
        return Response({'code': 200, 'msg': '删除成功'})

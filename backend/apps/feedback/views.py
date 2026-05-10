from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from django.utils import timezone

from .models import Feedback, Favorite
from .serializers import (
    FeedbackSerializer, FeedbackCreateSerializer,
    FeedbackReplySerializer, FavoriteSerializer
)
from apps.books.models import Book


class FeedbackViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        if request.user.role == 'admin':
            feedbacks = Feedback.objects.all().order_by('-create_time')
        else:
            feedbacks = Feedback.objects.filter(user=request.user).order_by('-create_time')

        status_filter = request.query_params.get('status')
        if status_filter:
            feedbacks = feedbacks.filter(status=status_filter)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = FeedbackSerializer(feedbacks[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': feedbacks.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['post'])
    def submit(self, request):
        serializer = FeedbackCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        feedback = Feedback.objects.create(
            user=request.user,
            type=serializer.validated_data['type'],
            content=serializer.validated_data['content'],
            images=serializer.validated_data.get('images')
        )

        return Response({
            'code': 200,
            'msg': '反馈提交成功',
            'data': FeedbackSerializer(feedback).data
        }, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def reply(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            feedback = Feedback.objects.get(pk=pk)
        except Feedback.DoesNotExist:
            return Response({'code': 404, 'msg': '反馈不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = FeedbackReplySerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '回复内容不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        feedback.reply = serializer.validated_data['reply']
        feedback.reply_time = timezone.now()
        feedback.status = 'replied'
        feedback.save()

        return Response({'code': 200, 'msg': '回复成功', 'data': FeedbackSerializer(feedback).data})


class FavoriteViewSet(viewsets.ViewSet):
    permission_classes = []

    def list(self, request):
        if not request.user.is_authenticated:
            return Response({'code': 200, 'msg': 'success', 'data': []})
        
        favorites = Favorite.objects.filter(user=request.user).order_by('-create_time')
        serializer = FavoriteSerializer(favorites, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['post'])
    def add(self, request):
        if not request.user.is_authenticated:
            return Response({'code': 401, 'msg': '请先登录'}, status=status.HTTP_401_UNAUTHORIZED)

        book_id = request.data.get('book_id')
        if not book_id:
            return Response({'code': 400, 'msg': '图书ID不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            book = Book.objects.get(pk=book_id)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        favorite, created = Favorite.objects.get_or_create(user=request.user, book=book)

        if not created:
            return Response({'code': 400, 'msg': '已收藏'}, status=status.HTTP_400_BAD_REQUEST)

        return Response({'code': 200, 'msg': '收藏成功'}, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['delete'])
    def remove(self, request, pk=None):
        if not request.user.is_authenticated:
            return Response({'code': 401, 'msg': '请先登录'}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            favorite = Favorite.objects.get(pk=pk, user=request.user)
        except Favorite.DoesNotExist:
            return Response({'code': 404, 'msg': '收藏不存在'}, status=status.HTTP_404_NOT_FOUND)

        favorite.delete()
        return Response({'code': 200, 'msg': '取消收藏成功'})

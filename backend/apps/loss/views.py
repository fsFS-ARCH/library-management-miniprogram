from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from .models import LossReport
from .serializers import LossReportSerializer, LossReportCreateSerializer, LossReportHandleSerializer
from apps.books.models import Book
from apps.notifications.utils import send_notification


class LossReportViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        reports = LossReport.objects.filter(user=request.user).order_by('-create_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = LossReportSerializer(reports[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': reports.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['post'])
    def report(self, request):
        serializer = LossReportCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        book_id = serializer.validated_data['book_id']
        borrow_id = serializer.validated_data.get('borrow_id')
        report_type = serializer.validated_data['type']
        description = serializer.validated_data['description']

        try:
            book = Book.objects.get(pk=book_id)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        report = LossReport.objects.create(
            user=request.user,
            book=book,
            borrow_record_id=borrow_id,
            type=report_type,
            description=description
        )

        return Response({
            'code': 200,
            'msg': '报修提交成功',
            'data': LossReportSerializer(report).data
        }, status=status.HTTP_201_CREATED)


class AdminLossReportViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        reports = LossReport.objects.all().order_by('-create_time')
        status_filter = request.query_params.get('status')
        if status_filter:
            reports = reports.filter(status=status_filter)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = LossReportSerializer(reports[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': reports.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=True, methods=['post'])
    def handle(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            report = LossReport.objects.get(pk=pk)
        except LossReport.DoesNotExist:
            return Response({'code': 404, 'msg': '报修记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = LossReportHandleSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        report.status = serializer.validated_data['status']
        if 'compensation_fee' in serializer.validated_data:
            report.compensation_fee = serializer.validated_data['compensation_fee']
        report.handle_by = request.user
        report.handle_time = timezone.now()
        report.save()

        send_notification(
            report.user,
            'loss_handled',
            f'您的丢损报修已处理',
            f'《{report.book.title}》报修已被{report.status}'
        )

        return Response({'code': 200, 'msg': '处理成功', 'data': LossReportSerializer(report).data})

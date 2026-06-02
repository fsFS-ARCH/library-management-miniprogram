from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
from django.conf import settings

from .models import BorrowRecord, ReservationRecord, RenewRecord, OverdueSetting
from .serializers import (
    BorrowRecordSerializer, BorrowRecordListSerializer,
    BorrowApplySerializer, RenewSerializer,
    ReservationRecordSerializer, ReservationSerializer,
    OverdueSettingSerializer
)
from apps.books.models import Book
from apps.users.models import BorrowingLimit
from apps.notifications.utils import send_notification


class BorrowRecordViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        status_filter = request.query_params.get('status')
        user = request.user

        if user.role == 'admin':
            records = BorrowRecord.objects.all().order_by('-create_time')
        else:
            records = BorrowRecord.objects.filter(user=user).order_by('-create_time')

        if status_filter:
            records = records.filter(status=status_filter)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = BorrowRecordListSerializer(records[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': records.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['post'])
    def apply(self, request):
        serializer = BorrowApplySerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        user = request.user
        book_id = serializer.validated_data['book_id']

        if user.role not in ['student', 'teacher']:
            return Response({'code': 403, 'msg': '只有学生和教师可以借书'}, status=status.HTTP_403_FORBIDDEN)

        try:
            book = Book.objects.get(pk=book_id, status=1)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在或已下架'}, status=status.HTTP_404_NOT_FOUND)

        if book.available_count <= 0:
            return Response({'code': 400, 'msg': '图书已全部借出'}, status=status.HTTP_400_BAD_REQUEST)

        active_borrow = BorrowRecord.objects.filter(user=user, book=book, status__in=['pending', 'approved']).first()
        if active_borrow:
            return Response({'code': 400, 'msg': '您已借阅或申请借阅此图书'}, status=status.HTTP_400_BAD_REQUEST)

        limit, _ = BorrowingLimit.objects.get_or_create(
            role=user.role,
            defaults={'max_borrow_count': 5, 'borrow_days': 15, 'renew_times': 2, 'renew_extra_days': 7}
        )

        user_borrow_count = BorrowRecord.objects.filter(user=user, status='approved').count()
        if user_borrow_count >= limit.max_borrow_count:
            return Response({'code': 400, 'msg': f'您已达到最大借阅数量({limit.max_borrow_count}本)'}, status=status.HTTP_400_BAD_REQUEST)

        record = BorrowRecord.objects.create(
            user=user,
            book=book,
            status='approved',
            borrow_date=timezone.now().date(),
            due_date=timezone.now().date() + timedelta(days=limit.borrow_days),
            operator=request.user if request.user.role == 'admin' else None
        )

        book.decrease_available()

        send_notification(user, 'borrow_approved', f'您已成功借阅《{book.title}》', f'借阅成功，请于{record.due_date}前归还')

        return Response({
            'code': 200,
            'msg': '借阅成功',
            'data': BorrowRecordSerializer(record).data
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def renew(self, request):
        serializer = RenewSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        user = request.user
        borrow_id = serializer.validated_data['borrow_id']

        try:
            record = BorrowRecord.objects.get(pk=borrow_id, user=user, status='approved')
        except BorrowRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '借阅记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        if record.renew_count >= 2:
            return Response({'code': 400, 'msg': '已达到最大续借次数'}, status=status.HTTP_400_BAD_REQUEST)

        limit, _ = BorrowingLimit.objects.get_or_create(
            role=user.role,
            defaults={'max_borrow_count': 5, 'borrow_days': 15, 'renew_times': 2, 'renew_extra_days': 7}
        )

        old_due_date = record.due_date
        record.due_date = record.due_date + timedelta(days=limit.renew_extra_days)
        record.renew_count += 1
        record.save()

        RenewRecord.objects.create(
            borrow=record,
            user=user,
            old_due_date=old_due_date,
            new_due_date=record.due_date,
            operator=request.user if request.user.role == 'admin' else None
        )

        send_notification(user, 'renew', f'《{record.book.title}》续借成功', f'新应还日期：{record.due_date}')

        return Response({
            'code': 200,
            'msg': '续借成功',
            'data': BorrowRecordSerializer(record).data
        })

    @action(detail=False, methods=['post'])
    def return_book(self, request):
        borrow_id = request.data.get('borrow_id')

        if not borrow_id:
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        user = request.user

        try:
            record = BorrowRecord.objects.get(pk=borrow_id, user=user, status='approved')
        except BorrowRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '借阅记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        record.status = 'returned'
        record.return_date = timezone.now().date()
        record.save()

        record.book.increase_available()

        if record.return_date > record.due_date:
            setting = OverdueSetting.objects.first()
            overdue_days = (record.return_date - record.due_date).days
            overdue_fee = overdue_days * float(setting.fee_per_day if setting else 0.1)
            record.overdue_fee = overdue_fee
            record.save()
            send_notification(user, 'overdue', f'《{record.book.title}》已逾期', f'逾期{overdue_days}天，罚款{overdue_fee}元')
        else:
            send_notification(user, 'return', f'《{record.book.title}》已归还', '归还成功，感谢您的使用')

        return Response({
            'code': 200,
            'msg': '还书成功',
            'data': BorrowRecordSerializer(record).data
        })


class ReservationViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        reservations = ReservationRecord.objects.filter(user=request.user).order_by('-create_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = ReservationRecordSerializer(reservations[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': reservations.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['post'])
    def reserve(self, request):
        serializer = ReservationSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        user = request.user
        book_id = serializer.validated_data['book_id']

        try:
            book = Book.objects.get(pk=book_id, status=1)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        active_reservation = ReservationRecord.objects.filter(
            user=user, book=book, status__in=['pending', 'ready']
        ).first()
        if active_reservation:
            return Response({'code': 400, 'msg': '您已预约此图书'}, status=status.HTTP_400_BAD_REQUEST)

        reservation = ReservationRecord.objects.create(
            user=user,
            book=book,
            status='ready',
            pickup_date=timezone.now().date(),
            expire_date=timezone.now().date() + timedelta(days=3)
        )

        send_notification(user, 'reserve', f'《{book.title}》预约成功', '请尽快到图书馆取书')

        return Response({
            'code': 200,
            'msg': '预约成功',
            'data': ReservationRecordSerializer(reservation).data
        }, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        try:
            reservation = ReservationRecord.objects.get(pk=pk, user=request.user)
        except ReservationRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '预约记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        reservation.status = 'cancelled'
        reservation.save()

        return Response({'code': 200, 'msg': '预约已取消'})


class AdminBorrowViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def pending(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        records = BorrowRecord.objects.filter(status='pending').order_by('-create_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = BorrowRecordSerializer(records[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': records.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            record = BorrowRecord.objects.get(pk=pk, status='pending')
        except BorrowRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '借阅申请不存在'}, status=status.HTTP_404_NOT_FOUND)

        book = record.book
        if book.available_count <= 0:
            return Response({'code': 400, 'msg': '图书已全部借出'}, status=status.HTTP_400_BAD_REQUEST)

        record.status = 'approved'
        record.borrow_date = timezone.now().date()

        limit, _ = BorrowingLimit.objects.get_or_create(
            role=record.user.role,
            defaults={'max_borrow_count': 5, 'borrow_days': 15, 'renew_times': 2, 'renew_extra_days': 7}
        )
        record.due_date = timezone.now().date() + timedelta(days=limit.borrow_days)
        record.operator = request.user
        record.save()

        book.decrease_available()

        send_notification(record.user, 'borrow_approved', f'您的借阅申请已通过', f'《{book.title}》，请于{record.due_date}前归还')

        return Response({'code': 200, 'msg': '审批成功', 'data': BorrowRecordSerializer(record).data})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            record = BorrowRecord.objects.get(pk=pk, status='pending')
        except BorrowRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '借阅申请不存在'}, status=status.HTTP_404_NOT_FOUND)

        record.status = 'rejected'
        record.operator = request.user
        record.remark = request.data.get('remark', '')
        record.save()

        send_notification(record.user, 'borrow_rejected', f'您的借阅申请被拒绝', f'《{record.book.title}》')

        return Response({'code': 200, 'msg': '已拒绝'})

    @action(detail=True, methods=['post'])
    def process_return(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            record = BorrowRecord.objects.get(pk=pk, status__in=['approved', 'overdue'])
        except BorrowRecord.DoesNotExist:
            return Response({'code': 404, 'msg': '借阅记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        record.status = 'returned'
        record.return_date = timezone.now().date()
        record.operator = request.user

        if record.return_date > record.due_date:
            setting = OverdueSetting.objects.first()
            overdue_days = (record.return_date - record.due_date).days
            overdue_fee = overdue_days * float(setting.fee_per_day if setting else 0.1)
            record.overdue_fee = overdue_fee

        record.save()
        record.book.increase_available()

        send_notification(record.user, 'return', f'《{record.book.title}》已归还', f'归还成功{"，逾期罚款：" + str(record.overdue_fee) + "元" if record.overdue_fee > 0 else ""}')

        return Response({'code': 200, 'msg': '还书处理成功', 'data': BorrowRecordSerializer(record).data})

    @action(detail=False, methods=['get'])
    def overdue(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        records = BorrowRecord.objects.filter(status='approved', due_date__lt=timezone.now().date()).order_by('due_date')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = BorrowRecordSerializer(records[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': records.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['get'])
    def reservation_pending(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        reservations = ReservationRecord.objects.filter(status='pending').order_by('-create_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = ReservationRecordSerializer(reservations[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': reservations.count(),
                'page': page,
                'page_size': page_size
            }
        })

    @action(detail=False, methods=['post'])
    def set_fee(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        setting, _ = OverdueSetting.objects.get_or_create(pk=1)
        setting.fee_per_day = request.data.get('fee_per_day', 0.1)
        setting.save()

        return Response({'code': 200, 'msg': '设置成功', 'data': OverdueSettingSerializer(setting).data})

    @action(detail=False, methods=['get'])
    def reservations(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        queryset = ReservationRecord.objects.all().order_by('-create_time')
        status_filter = request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = ReservationRecordSerializer(queryset[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': queryset.count(),
                'page': page,
                'page_size': page_size
            }
        })

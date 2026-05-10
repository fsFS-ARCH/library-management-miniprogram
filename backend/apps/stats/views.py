from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta

from apps.users.models import User
from apps.books.models import Book, BookCategory
from apps.borrow.models import BorrowRecord, OverdueSetting


class StatsViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def overview(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        today = timezone.now().date()
        month_start = today.replace(day=1)

        total_users = User.objects.filter(is_active=True, is_superuser=False).count()
        total_books = Book.objects.filter(status=1).count()

        today_borrow = BorrowRecord.objects.filter(borrow_date=today).count()
        today_return = BorrowRecord.objects.filter(return_date=today, status='returned').count()
        month_borrow = BorrowRecord.objects.filter(borrow_date__gte=month_start).count()

        active_borrow = BorrowRecord.objects.filter(status='approved').count()
        overdue_records = BorrowRecord.objects.filter(status='approved', due_date__lt=today)
        overdue_count = overdue_records.count()

        setting = OverdueSetting.objects.first()
        total_overdue_fee = sum([r.overdue_fee for r in overdue_records])

        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'total_users': total_users,
                'total_books': total_books,
                'today_borrow': today_borrow,
                'today_return': today_return,
                'month_borrow': month_borrow,
                'active_borrow': active_borrow,
                'overdue_count': overdue_count,
                'total_overdue_fee': float(total_overdue_fee),
                'fee_per_day': float(setting.fee_per_day if setting else 0.1)
            }
        })

    @action(detail=False, methods=['get'])
    def borrow_ranking(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        ranking = BorrowRecord.objects.values('user__real_name', 'user__student_id').annotate(
            count=Count('id')
        ).order_by('-count')[:20]

        return Response({
            'code': 200,
            'msg': 'success',
            'data': list(ranking)
        })

    @action(detail=False, methods=['get'])
    def book_ranking(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)

        ranking = BorrowRecord.objects.filter(
            borrow_date__gte=start_date
        ).values('book__title', 'book__author', 'book__cover_url').annotate(
            count=Count('id')
        ).order_by('-count')[:20]

        result = []
        for item in ranking:
            result.append({
                'title': item['book__title'],
                'author': item['book__author'],
                'cover_url': item['book__cover_url'],
                'borrow_count': item['count']
            })

        return Response({
            'code': 200,
            'msg': 'success',
            'data': result
        })

    @action(detail=False, methods=['get'])
    def overdue(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        today = timezone.now().date()

        overdue_list = BorrowRecord.objects.filter(
            status='approved',
            due_date__lt=today
        ).select_related('user', 'book').order_by('due_date')

        result = []
        setting = OverdueSetting.objects.first()
        fee_per_day = float(setting.fee_per_day if setting else 0.1)

        for record in overdue_list:
            overdue_days = (today - record.due_date).days
            result.append({
                'id': record.id,
                'user_name': record.user.real_name,
                'student_id': record.user.student_id,
                'book_title': record.book.title,
                'due_date': record.due_date,
                'overdue_days': overdue_days,
                'overdue_fee': round(overdue_days * fee_per_day, 2)
            })

        return Response({
            'code': 200,
            'msg': 'success',
            'data': result
        })

    @action(detail=False, methods=['get'])
    def category(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        categories = BookCategory.objects.annotate(
            book_count=Count('books'),
            borrow_count=Count('books__borrow_records')
        ).order_by('-borrow_count')

        result = []
        for cat in categories:
            result.append({
                'id': cat.id,
                'name': cat.name,
                'book_count': cat.book_count,
                'borrow_count': cat.borrow_count
            })

        return Response({
            'code': 200,
            'msg': 'success',
            'data': result
        })

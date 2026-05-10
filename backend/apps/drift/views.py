from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone

from .models import BookDrift, BookDonation
from .serializers import (
    BookDriftSerializer, BookDriftCreateSerializer,
    BookDonationSerializer, BookDonationCreateSerializer
)
from apps.notifications.utils import send_notification


class BookDriftViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        drifts = BookDrift.objects.filter(status='donated').order_by('-create_time')
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        serializer = BookDriftSerializer(drifts[start:end], many=True)
        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': serializer.data,
                'total': drifts.count(),
                'page': page,
                'page_size': page_size
            }
        })

    def retrieve(self, request, pk=None):
        try:
            drift = BookDrift.objects.get(pk=pk)
        except BookDrift.DoesNotExist:
            return Response({'code': 404, 'msg': '漂流图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookDriftSerializer(drift)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def donate(self, request):
        serializer = BookDriftCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        drift = BookDrift.objects.create(
            donor=request.user,
            title=serializer.validated_data['title'],
            author=serializer.validated_data.get('author'),
            cover_url=serializer.validated_data.get('cover_url'),
            description=serializer.validated_data.get('description'),
            donor_message=serializer.validated_data.get('donor_message')
        )

        return Response({
            'code': 200,
            'msg': '捐赠成功',
            'data': BookDriftSerializer(drift).data
        }, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def claim(self, request, pk=None):
        try:
            drift = BookDrift.objects.get(pk=pk, status='donated')
        except BookDrift.DoesNotExist:
            return Response({'code': 404, 'msg': '漂流图书不存在或已被领取'}, status=status.HTTP_404_NOT_FOUND)

        if request.user == drift.donor:
            return Response({'code': 400, 'msg': '不能领取自己捐赠的图书'}, status=status.HTTP_400_BAD_REQUEST)

        drift.status = 'claimed'
        drift.claimer = request.user
        drift.claim_time = timezone.now()
        drift.save()

        send_notification(
            drift.donor,
            'system',
            '您的图书被领取',
            f'您捐赠的《{drift.title}》已被{request.user.real_name}领取'
        )

        return Response({'code': 200, 'msg': '领取成功', 'data': BookDriftSerializer(drift).data})

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_donations(self, request):
        drifts = BookDrift.objects.filter(donor=request.user).order_by('-create_time')
        serializer = BookDriftSerializer(drifts, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_claims(self, request):
        drifts = BookDrift.objects.filter(claimer=request.user).order_by('-create_time')
        serializer = BookDriftSerializer(drifts, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})


class BookDonationViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'])
    def donate(self, request):
        serializer = BookDonationCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误'}, status=status.HTTP_400_BAD_REQUEST)

        donation = BookDonation.objects.create(
            user=request.user,
            title=serializer.validated_data['title'],
            author=serializer.validated_data.get('author'),
            isbn=serializer.validated_data.get('isbn'),
            cover_url=serializer.validated_data.get('cover_url'),
            description=serializer.validated_data.get('description'),
            quantity=serializer.validated_data.get('quantity', 1)
        )

        return Response({
            'code': 200,
            'msg': '捐赠提交成功',
            'data': BookDonationSerializer(donation).data
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def my(self, request):
        donations = BookDonation.objects.filter(user=request.user).order_by('-create_time')
        serializer = BookDonationSerializer(donations, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['get'])
    def pending(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        donations = BookDonation.objects.filter(status='pending').order_by('-create_time')
        serializer = BookDonationSerializer(donations, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            donation = BookDonation.objects.get(pk=pk, status='pending')
        except BookDonation.DoesNotExist:
            return Response({'code': 404, 'msg': '捐赠记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        donation.status = 'approved'
        donation.save()

        send_notification(donation.user, 'system', '您的捐赠申请已通过', f'《{donation.title}》已通过审核')

        return Response({'code': 200, 'msg': '审核通过'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            donation = BookDonation.objects.get(pk=pk, status='pending')
        except BookDonation.DoesNotExist:
            return Response({'code': 404, 'msg': '捐赠记录不存在'}, status=status.HTTP_404_NOT_FOUND)

        donation.status = 'rejected'
        donation.admin_note = request.data.get('remark', '')
        donation.save()

        send_notification(donation.user, 'system', '您的捐赠申请被拒绝', f'《{donation.title}》')

        return Response({'code': 200, 'msg': '已拒绝'})

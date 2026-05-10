from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BorrowRecordViewSet, ReservationViewSet, AdminBorrowViewSet

router = DefaultRouter()
router.register(r'records', BorrowRecordViewSet, basename='borrow-records')
router.register(r'reservation', ReservationViewSet, basename='reservation')
router.register(r'admin', AdminBorrowViewSet, basename='admin-borrow')

urlpatterns = [
    path('', include(router.urls)),
]

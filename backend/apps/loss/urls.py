from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LossReportViewSet, AdminLossReportViewSet

router = DefaultRouter()
router.register(r'my', LossReportViewSet, basename='my-loss')
router.register(r'admin', AdminLossReportViewSet, basename='admin-loss')

urlpatterns = [
    path('', include(router.urls)),
]

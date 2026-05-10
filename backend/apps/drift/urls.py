from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookDriftViewSet, BookDonationViewSet

router = DefaultRouter()
router.register(r'drift', BookDriftViewSet, basename='drift')
router.register(r'donation', BookDonationViewSet, basename='donation')

urlpatterns = [
    path('', include(router.urls)),
]

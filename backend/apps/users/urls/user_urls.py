from django.urls import path, include
from rest_framework.routers import DefaultRouter
from ..views import UserProfileView, UserViewSet, BorrowingLimitViewSet

router = DefaultRouter()
router.register(r'list', UserViewSet, basename='users')
router.register(r'limits', BorrowingLimitViewSet, basename='limits')

urlpatterns = [
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('', include(router.urls)),
]

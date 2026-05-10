from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, BookCategoryViewSet

router = DefaultRouter()
router.register(r'categories', BookCategoryViewSet, basename='categories')
router.register(r'', BookViewSet, basename='books')

urlpatterns = [
    path('', include(router.urls)),
]

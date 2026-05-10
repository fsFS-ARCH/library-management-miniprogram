from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def welcome(request):
    return JsonResponse({'message': 'Welcome to the Book Management System API', 'status': 'running'})

urlpatterns = [
    path('', welcome),
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.users.urls.auth_urls')),
    path('api/users/', include('apps.users.urls.user_urls')),
    path('api/books/', include('apps.books.urls')),
    path('api/borrow/', include('apps.borrow.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/loss/', include('apps.loss.urls')),
    path('api/drift/', include('apps.drift.urls')),
    path('api/announcements/', include('apps.announcements.urls')),
    path('api/feedback/', include('apps.feedback.urls')),
    path('api/favorites/', include('apps.feedback.urls_favorites')),
    path('api/stats/', include('apps.stats.urls')),
]

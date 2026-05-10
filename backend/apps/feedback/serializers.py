from rest_framework import serializers
from .models import Feedback, Favorite
from apps.books.serializers import BookListSerializer


class FeedbackSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.real_name', read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'user', 'user_name', 'type', 'content', 'images',
                  'status', 'reply', 'reply_time', 'create_time']


class FeedbackCreateSerializer(serializers.Serializer):
    type = serializers.CharField(required=True, max_length=50)
    content = serializers.CharField(required=True)
    images = serializers.CharField(required=False)


class FeedbackReplySerializer(serializers.Serializer):
    reply = serializers.CharField(required=True)


class FavoriteSerializer(serializers.ModelSerializer):
    book = BookListSerializer(read_only=True)

    class Meta:
        model = Favorite
        fields = ['id', 'user', 'book', 'create_time']

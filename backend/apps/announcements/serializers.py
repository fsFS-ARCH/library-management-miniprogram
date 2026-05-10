from rest_framework import serializers
from .models import Announcement


class AnnouncementSerializer(serializers.ModelSerializer):
    create_by_name = serializers.CharField(source='create_by.real_name', read_only=True)

    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'type', 'is_top', 'publish_date',
                  'create_by', 'create_by_name', 'create_time']


class AnnouncementCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = ['title', 'content', 'type', 'is_top']

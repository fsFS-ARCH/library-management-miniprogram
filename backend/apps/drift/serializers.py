from rest_framework import serializers
from .models import BookDrift, BookDonation


class BookDriftSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.real_name', read_only=True)
    claimer_name = serializers.CharField(source='claimer.real_name', read_only=True)

    class Meta:
        model = BookDrift
        fields = ['id', 'donor', 'donor_name', 'book', 'title', 'author', 'cover_url',
                  'description', 'donor_message', 'status', 'claimer', 'claimer_name',
                  'claim_time', 'create_time']


class BookDriftCreateSerializer(serializers.Serializer):
    book_id = serializers.IntegerField(required=False)
    title = serializers.CharField(required=True, max_length=200)
    author = serializers.CharField(required=False, max_length=100)
    cover_url = serializers.CharField(required=False, max_length=255)
    description = serializers.CharField(required=False)
    donor_message = serializers.CharField(required=False)


class BookDonationSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.real_name', read_only=True)

    class Meta:
        model = BookDonation
        fields = ['id', 'user', 'user_name', 'title', 'author', 'isbn', 'cover_url',
                  'description', 'quantity', 'status', 'admin_note', 'create_time']


class BookDonationCreateSerializer(serializers.Serializer):
    title = serializers.CharField(required=True, max_length=200)
    author = serializers.CharField(required=False, max_length=100)
    isbn = serializers.CharField(required=False, max_length=20)
    cover_url = serializers.CharField(required=False, max_length=255)
    description = serializers.CharField(required=False)
    quantity = serializers.IntegerField(default=1)

from rest_framework import serializers
from .models import BorrowRecord, ReservationRecord, RenewRecord, OverdueSetting
from apps.books.serializers import BookListSerializer


class BorrowRecordSerializer(serializers.ModelSerializer):
    book = BookListSerializer(read_only=True)
    book_id = serializers.IntegerField(write_only=True)
    user_name = serializers.CharField(source='user.real_name', read_only=True)

    class Meta:
        model = BorrowRecord
        fields = ['id', 'user', 'user_name', 'book', 'book_id', 'borrow_date',
                  'due_date', 'return_date', 'status', 'renew_count', 'overdue_fee',
                  'operator', 'remark', 'create_time', 'update_time']


class BorrowRecordListSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    book_cover = serializers.CharField(source='book.cover_url', read_only=True)
    book_author = serializers.CharField(source='book.author', read_only=True)
    book_id = serializers.IntegerField(source='book.id', read_only=True)
    user_name = serializers.CharField(source='user.real_name', read_only=True)

    class Meta:
        model = BorrowRecord
        fields = ['id', 'book_id', 'book_title', 'book_cover', 'book_author', 'user_name', 'borrow_date',
                  'due_date', 'return_date', 'status', 'renew_count', 'overdue_fee']


class BorrowApplySerializer(serializers.Serializer):
    book_id = serializers.IntegerField(required=True)


class RenewSerializer(serializers.Serializer):
    borrow_id = serializers.IntegerField(required=True)


class ReservationRecordSerializer(serializers.ModelSerializer):
    book = BookListSerializer(read_only=True)
    user_name = serializers.CharField(source='user.real_name', read_only=True)

    class Meta:
        model = ReservationRecord
        fields = ['id', 'user', 'user_name', 'book', 'reserve_date', 'pickup_date',
                  'expire_date', 'status', 'operator', 'create_time']


class ReservationSerializer(serializers.Serializer):
    book_id = serializers.IntegerField(required=True)


class OverdueSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = OverdueSetting
        fields = '__all__'

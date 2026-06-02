from rest_framework import serializers
from .models import LossReport
from apps.books.serializers import BookListSerializer


class LossReportSerializer(serializers.ModelSerializer):
    book = BookListSerializer(read_only=True)
    user_name = serializers.CharField(source='user.real_name', read_only=True)
    handle_by_name = serializers.CharField(source='handle_by.real_name', read_only=True)

    class Meta:
        model = LossReport
        fields = ['id', 'user', 'user_name', 'book', 'borrow_record', 'type', 'description',
                  'compensation_fee', 'status', 'handle_by', 'handle_by_name',
                  'handle_time', 'create_time']


class LossReportCreateSerializer(serializers.Serializer):
    book_id = serializers.IntegerField(required=True)
    borrow_id = serializers.IntegerField(required=False)
    type = serializers.ChoiceField(choices=['loss', 'damage'])
    description = serializers.CharField(required=True)


class LossReportHandleSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=['approved', 'rejected'])
    compensation_fee = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    remark = serializers.CharField(required=False)

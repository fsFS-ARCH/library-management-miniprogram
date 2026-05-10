from rest_framework import serializers
from .models import User, UserProfile, BorrowingLimit


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['gender', 'email', 'address', 'birthday', 'bio']


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(required=False)
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'phone', 'email', 'role',
                  'student_id', 'real_name', 'department', 'avatar', 'status', 'profile']
        read_only_fields = ['id']

    def create(self, validated_data):
        profile_data = validated_data.pop('profile', None)
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        if profile_data:
            UserProfile.objects.create(user=user, **profile_data)
        return user

    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', None)
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()

        if profile_data:
            profile = instance.profile
            for attr, value in profile_data.items():
                setattr(profile, attr, value)
            profile.save()

        return instance


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'phone', 'role', 'student_id', 'real_name',
                  'department', 'avatar', 'status', 'create_time']


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, min_length=6)


class WechatLoginSerializer(serializers.Serializer):
    code = serializers.CharField(required=True, help_text='微信授权code')
    encrypted_data = serializers.CharField(required=False, help_text='encrypted_data')
    iv = serializers.CharField(required=False, help_text='iv')


class SMSSendSerializer(serializers.Serializer):
    phone = serializers.CharField(required=True, min_length=11, max_length=11)


class SMSVerifySerializer(serializers.Serializer):
    phone = serializers.CharField(required=True)
    code = serializers.CharField(required=True, min_length=4, max_length=6)


class BorrowingLimitSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowingLimit
        fields = '__all__'

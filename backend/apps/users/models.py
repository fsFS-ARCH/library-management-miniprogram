from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError('用户名不能为空')
        user = self.model(username=username, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(username, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = [
        ('student', '学生'),
        ('teacher', '教师'),
        ('admin', '管理员'),
    ]
    STATUS_CHOICES = [
        (0, '禁用'),
        (1, '正常'),
    ]

    username = models.CharField(max_length=50, unique=True, verbose_name='用户名')
    openid = models.CharField(max_length=64, blank=True, null=True, unique=True, verbose_name='微信OpenID')
    phone = models.CharField(max_length=20, blank=True, null=True, unique=True, verbose_name='手机号')
    email = models.EmailField(blank=True, null=True, verbose_name='邮箱')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student', verbose_name='角色')
    student_id = models.CharField(max_length=20, blank=True, null=True, verbose_name='学号/工号')
    real_name = models.CharField(max_length=50, blank=True, default='', verbose_name='真实姓名')
    department = models.CharField(max_length=100, blank=True, null=True, verbose_name='院系/部门')
    avatar = models.CharField(max_length=255, blank=True, null=True, verbose_name='头像URL')
    status = models.IntegerField(choices=STATUS_CHOICES, default=1, verbose_name='账号状态')
    is_staff = models.BooleanField(default=False, verbose_name='是否为员工')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    update_time = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['real_name']

    class Meta:
        db_table = 'users'
        verbose_name = '用户'
        verbose_name_plural = '用户'

    def __str__(self):
        return f"{self.real_name}({self.username})"


class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('male', '男'),
        ('female', '女'),
        ('other', '其他'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='用户')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True, verbose_name='性别')
    email = models.EmailField(blank=True, null=True, verbose_name='邮箱')
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name='地址')
    birthday = models.DateField(blank=True, null=True, verbose_name='生日')
    bio = models.TextField(blank=True, null=True, verbose_name='个人简介')

    class Meta:
        db_table = 'user_profiles'
        verbose_name = '用户扩展信息'
        verbose_name_plural = '用户扩展信息'


class BorrowingLimit(models.Model):
    ROLE_CHOICES = [
        ('student', '学生'),
        ('teacher', '教师'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name='角色')
    max_borrow_count = models.IntegerField(default=5, verbose_name='最大借阅数量')
    borrow_days = models.IntegerField(default=15, verbose_name='借阅天数')
    renew_times = models.IntegerField(default=2, verbose_name='可续借次数')
    renew_extra_days = models.IntegerField(default=7, verbose_name='续借额外天数')

    class Meta:
        db_table = 'borrowing_limits'
        verbose_name = '借阅限制'
        verbose_name_plural = '借阅限制'

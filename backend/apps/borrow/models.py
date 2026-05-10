from django.db import models
from django.conf import settings


class BorrowRecord(models.Model):
    STATUS_CHOICES = [
        ('pending', '待审批'),
        ('approved', '已借出'),
        ('returned', '已归还'),
        ('rejected', '已拒绝'),
        ('overdue', '已逾期'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='borrow_records', verbose_name='用户')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, related_name='borrow_records', verbose_name='图书')
    borrow_date = models.DateField(null=True, blank=True, verbose_name='借阅日期')
    due_date = models.DateField(null=True, blank=True, verbose_name='应还日期')
    return_date = models.DateField(null=True, blank=True, verbose_name='实际归还日期')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    renew_count = models.IntegerField(default=0, verbose_name='续借次数')
    overdue_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='逾期费用')
    operator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='handled_borrows', verbose_name='操作员')
    remark = models.TextField(blank=True, null=True, verbose_name='备注')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    update_time = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'borrow_records'
        verbose_name = '借阅记录'
        verbose_name_plural = '借阅记录'
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.user.real_name} - {self.book.title}"


class ReservationRecord(models.Model):
    STATUS_CHOICES = [
        ('pending', '待处理'),
        ('ready', '可取'),
        ('expired', '已过期'),
        ('cancelled', '已取消'),
        ('completed', '已完成'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reservations', verbose_name='用户')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, related_name='reservations', verbose_name='图书')
    reserve_date = models.DateField(auto_now_add=True, verbose_name='预约日期')
    pickup_date = models.DateField(null=True, blank=True, verbose_name='取书日期')
    expire_date = models.DateField(null=True, blank=True, verbose_name='过期日期')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    operator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='handled_reservations', verbose_name='操作员')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'reservation_records'
        verbose_name = '预约记录'
        verbose_name_plural = '预约记录'
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.user.real_name} - {self.book.title}"


class RenewRecord(models.Model):
    borrow = models.ForeignKey(BorrowRecord, on_delete=models.CASCADE, related_name='renew_records', verbose_name='借阅记录')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='用户')
    old_due_date = models.DateField(verbose_name='原应还日期')
    new_due_date = models.DateField(verbose_name='新应还日期')
    renew_date = models.DateField(auto_now_add=True, verbose_name='续借日期')
    operator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='handled_renews', verbose_name='操作员')

    class Meta:
        db_table = 'renew_records'
        verbose_name = '续借记录'
        verbose_name_plural = '续借记录'


class OverdueSetting(models.Model):
    fee_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=0.1, verbose_name='每日逾期费用')
    max_overdue_days = models.IntegerField(default=30, verbose_name='最大逾期天数')
    auto_remind_days = models.IntegerField(default=3, verbose_name='提前提醒天数')

    class Meta:
        db_table = 'overdue_settings'
        verbose_name = '逾期设置'
        verbose_name_plural = '逾期设置'

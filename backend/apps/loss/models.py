from django.db import models
from django.conf import settings


class LossReport(models.Model):
    TYPE_CHOICES = [
        ('loss', '丢失'),
        ('damage', '损坏'),
    ]
    STATUS_CHOICES = [
        ('pending', '待处理'),
        ('approved', '已确认'),
        ('rejected', '已拒绝'),
        ('paid', '已赔偿'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='loss_reports', verbose_name='用户')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, related_name='loss_reports', verbose_name='图书')
    borrow_record = models.ForeignKey('borrow.BorrowRecord', on_delete=models.SET_NULL, null=True, blank=True, related_name='loss_reports', verbose_name='借阅记录')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name='类型')
    description = models.TextField(verbose_name='说明')
    compensation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='赔偿金额')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    handle_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='handled_losses', verbose_name='处理人')
    handle_time = models.DateTimeField(null=True, blank=True, verbose_name='处理时间')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'loss_reports'
        verbose_name = '丢损报修'
        verbose_name_plural = '丢损报修'
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

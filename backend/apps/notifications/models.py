from django.db import models
from django.conf import settings


class Notification(models.Model):
    TYPE_CHOICES = [
        ('borrow', '借阅通知'),
        ('return', '归还通知'),
        ('reserve', '预约通知'),
        ('overdue', '逾期通知'),
        ('system', '系统通知'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications', verbose_name='用户')
    title = models.CharField(max_length=100, verbose_name='标题')
    content = models.TextField(verbose_name='内容')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='system', verbose_name='类型')
    is_read = models.BooleanField(default=False, verbose_name='是否已读')
    send_time = models.DateTimeField(auto_now_add=True, verbose_name='发送时间')

    class Meta:
        db_table = 'notifications'
        verbose_name = '消息通知'
        verbose_name_plural = '消息通知'
        ordering = ['-send_time']

    def __str__(self):
        return f"{self.user.username} - {self.title}"

from django.db import models
from django.conf import settings


class Feedback(models.Model):
    STATUS_CHOICES = [
        ('pending', '待回复'),
        ('replied', '已回复'),
        ('closed', '已关闭'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='feedbacks', verbose_name='用户')
    type = models.CharField(max_length=50, verbose_name='反馈类型')
    content = models.TextField(verbose_name='反馈内容')
    images = models.CharField(max_length=500, blank=True, null=True, verbose_name='图片')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    reply = models.TextField(blank=True, null=True, verbose_name='回复')
    reply_time = models.DateTimeField(null=True, blank=True, verbose_name='回复时间')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='提交时间')

    class Meta:
        db_table = 'feedback'
        verbose_name = '意见反馈'
        verbose_name_plural = '意见反馈'
        ordering = ['-create_time']


class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favorites', verbose_name='用户')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, related_name='favorites', verbose_name='图书')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='收藏时间')

    class Meta:
        db_table = 'favorites'
        verbose_name = '收藏'
        verbose_name_plural = '收藏'
        unique_together = ['user', 'book']

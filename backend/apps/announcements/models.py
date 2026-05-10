from django.db import models
from django.conf import settings


class Announcement(models.Model):
    TYPE_CHOICES = [
        ('notice', '通知'),
        ('rule', '规则'),
        ('event', '活动'),
    ]

    title = models.CharField(max_length=200, verbose_name='标题')
    content = models.TextField(verbose_name='内容')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='notice', verbose_name='类型')
    is_top = models.BooleanField(default=False, verbose_name='是否置顶')
    publish_date = models.DateField(auto_now_add=True, verbose_name='发布日期')
    create_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='announcements', verbose_name='创建人')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'announcements'
        verbose_name = '公告'
        verbose_name_plural = '公告'
        ordering = ['-is_top', '-create_time']

    def __str__(self):
        return self.title

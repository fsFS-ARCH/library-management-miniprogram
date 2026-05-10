from django.db import models
from django.conf import settings


class BorrowStatistics(models.Model):
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, related_name='statistics', verbose_name='图书')
    borrow_count = models.IntegerField(default=0, verbose_name='借阅次数')
    stat_date = models.DateField(auto_now_add=True, verbose_name='统计日期')

    class Meta:
        db_table = 'borrow_statistics'
        verbose_name = '借阅统计'
        verbose_name_plural = '借阅统计'

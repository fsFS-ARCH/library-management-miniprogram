from django.db import models
from django.conf import settings


class BookDrift(models.Model):
    STATUS_CHOICES = [
        ('donated', '已捐赠'),
        ('claimed', '已被领取'),
        ('expired', '已过期'),
    ]

    donor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='donated_books', verbose_name='捐赠者')
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, null=True, blank=True, related_name='drift_records', verbose_name='关联图书')
    title = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=100, blank=True, null=True, verbose_name='作者')
    cover_url = models.CharField(max_length=255, blank=True, null=True, verbose_name='封面')
    description = models.TextField(blank=True, null=True, verbose_name='图书描述')
    donor_message = models.TextField(blank=True, null=True, verbose_name='捐赠留言')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='donated', verbose_name='状态')
    claimer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='claimed_books', verbose_name='领取者')
    claim_time = models.DateTimeField(null=True, blank=True, verbose_name='领取时间')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='捐赠时间')

    class Meta:
        db_table = 'book_drifts'
        verbose_name = '图书漂流'
        verbose_name_plural = '图书漂流'
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.donor.username} - {self.title}"


class BookDonation(models.Model):
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已通过'),
        ('rejected', '已拒绝'),
        ('received', '已入库'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='donations', verbose_name='捐赠用户')
    title = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=100, blank=True, null=True, verbose_name='作者')
    isbn = models.CharField(max_length=20, blank=True, null=True, verbose_name='ISBN')
    cover_url = models.CharField(max_length=255, blank=True, null=True, verbose_name='封面')
    description = models.TextField(blank=True, null=True, verbose_name='描述')
    quantity = models.IntegerField(default=1, verbose_name='数量')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    admin_note = models.TextField(blank=True, null=True, verbose_name='管理员备注')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='提交时间')

    class Meta:
        db_table = 'book_donations'
        verbose_name = '闲置捐赠'
        verbose_name_plural = '闲置捐赠'
        ordering = ['-create_time']

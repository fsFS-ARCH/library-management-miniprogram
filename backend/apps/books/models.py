from django.db import models


class BookCategory(models.Model):
    name = models.CharField(max_length=50, verbose_name='分类名称')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', verbose_name='父分类')
    sort = models.IntegerField(default=0, verbose_name='排序')
    icon = models.CharField(max_length=500, blank=True, null=True, verbose_name='图标')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'book_categories'
        verbose_name = '图书分类'
        verbose_name_plural = '图书分类'
        ordering = ['sort', 'id']

    def __str__(self):
        return self.name


class Book(models.Model):
    STATUS_CHOICES = [(0, '下架'), (1, '上架')]

    isbn = models.CharField(max_length=20, blank=True, null=True, unique=True, verbose_name='ISBN')
    title = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=100, verbose_name='作者')
    publisher = models.CharField(max_length=100, blank=True, null=True, verbose_name='出版社')
    publish_date = models.DateField(blank=True, null=True, verbose_name='出版日期')
    category = models.ForeignKey(BookCategory, on_delete=models.SET_NULL, null=True, related_name='books', verbose_name='分类')
    cover_url = models.CharField(max_length=500, blank=True, null=True, verbose_name='封面图')
    description = models.TextField(blank=True, null=True, verbose_name='简介')
    total_count = models.IntegerField(default=1, verbose_name='馆藏总数')
    available_count = models.IntegerField(default=1, verbose_name='可借数量')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='价格')
    location = models.CharField(max_length=100, blank=True, null=True, verbose_name='馆藏位置')
    status = models.IntegerField(choices=STATUS_CHOICES, default=1, verbose_name='状态')
    is_hot = models.BooleanField(default=False, verbose_name='是否热门')
    is_new = models.BooleanField(default=False, verbose_name='是否新书')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    update_time = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'books'
        verbose_name = '图书'
        verbose_name_plural = '图书'
        ordering = ['-create_time']

    def __str__(self):
        return self.title

    def decrease_available(self):
        if self.available_count > 0:
            self.available_count -= 1
            self.save()
            return True
        return False

    def increase_available(self):
        if self.available_count < self.total_count:
            self.available_count += 1
            self.save()
            return True
        return False


class BookImage(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='images', verbose_name='图书')
    image_url = models.CharField(max_length=500, verbose_name='图片URL')
    is_primary = models.BooleanField(default=False, verbose_name='是否主图')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'book_images'
        verbose_name = '图书图片'
        verbose_name_plural = '图书图片'

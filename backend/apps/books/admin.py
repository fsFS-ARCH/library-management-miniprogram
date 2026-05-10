from django.contrib import admin
from .models import BookCategory, Book, BookImage

class BookCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'sort', 'parent', 'create_time')
    search_fields = ('name',)
    list_filter = ('parent',)
    ordering = ('sort', 'id')

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'category', 'total_count', 'available_count', 'price', 'status', 'is_hot', 'is_new')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('category', 'status', 'is_hot', 'is_new')
    list_editable = ('status', 'is_hot', 'is_new')
    ordering = ('-create_time',)

class BookImageAdmin(admin.ModelAdmin):
    list_display = ('book', 'image_url', 'is_primary', 'create_time')
    list_filter = ('is_primary',)

admin.site.register(BookCategory, BookCategoryAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(BookImage, BookImageAdmin)
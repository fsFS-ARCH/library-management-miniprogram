from rest_framework import serializers
from .models import Book, BookCategory, BookImage


class BookCategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = BookCategory
        fields = ['id', 'name', 'parent', 'sort', 'icon', 'children']

    def get_children(self, obj):
        children = obj.children.all()
        return BookCategorySerializer(children, many=True).data if children else []


class BookCategorySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookCategory
        fields = ['id', 'name', 'parent', 'sort', 'icon']


class BookImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookImage
        fields = ['id', 'image_url', 'is_primary']


class BookSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    images = BookImageSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'isbn', 'title', 'author', 'publisher', 'publish_date',
                  'category', 'category_name', 'cover_url', 'description',
                  'total_count', 'available_count', 'price', 'location',
                  'status', 'is_hot', 'is_new', 'images', 'create_time', 'update_time']


class BookListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'isbn', 'title', 'author', 'publisher', 'cover_url',
                  'category_name', 'available_count', 'is_hot', 'is_new']


class BookCreateSerializer(serializers.ModelSerializer):
    images = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        write_only=True
    )

    class Meta:
        model = Book
        fields = ['isbn', 'title', 'author', 'publisher', 'publish_date',
                  'category', 'cover_url', 'description', 'total_count',
                  'available_count', 'price', 'location', 'status', 'is_hot', 'is_new', 'images']

    def create(self, validated_data):
        images = validated_data.pop('images', [])
        book = Book.objects.create(**validated_data)

        for idx, img_url in enumerate(images):
            BookImage.objects.create(
                book=book,
                image_url=img_url,
                is_primary=(idx == 0)
            )

        return book

    def update(self, instance, validated_data):
        images = validated_data.pop('images', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if images is not None:
            instance.images.all().delete()
            for idx, img_url in enumerate(images):
                BookImage.objects.create(
                    book=instance,
                    image_url=img_url,
                    is_primary=(idx == 0)
                )

        return instance


class BookBatchImportSerializer(serializers.Serializer):
    books = serializers.ListField(
        child=serializers.DictField(),
        help_text='图书列表'
    )

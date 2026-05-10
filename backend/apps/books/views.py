from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Q
from datetime import date

from .models import Book, BookCategory
from .serializers import (
    BookSerializer, BookListSerializer, BookCreateSerializer,
    BookCategorySerializer, BookCategorySimpleSerializer,
    BookBatchImportSerializer
)


class BookCategoryViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        categories = BookCategory.objects.filter(parent__isnull=True).order_by('sort', 'id')
        serializer = BookCategorySerializer(categories, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    def create(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        serializer = BookCategorySimpleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '创建成功', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return Response({'code': 400, 'msg': '创建失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            category = BookCategory.objects.get(pk=pk)
        except BookCategory.DoesNotExist:
            return Response({'code': 404, 'msg': '分类不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookCategorySimpleSerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '更新成功', 'data': serializer.data})
        return Response({'code': 400, 'msg': '更新失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            category = BookCategory.objects.get(pk=pk)
        except BookCategory.DoesNotExist:
            return Response({'code': 404, 'msg': '分类不存在'}, status=status.HTTP_404_NOT_FOUND)

        if category.children.exists():
            return Response({'code': 400, 'msg': '请先删除子分类'}, status=status.HTTP_400_BAD_REQUEST)

        category.delete()
        return Response({'code': 200, 'msg': '删除成功'})


class BookViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        books = Book.objects.filter(status=1).order_by('-create_time')
        category_id = request.query_params.get('category')
        if category_id:
            books = books.filter(category_id=category_id)

        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 20))
        start = (page - 1) * page_size
        end = start + page_size

        books_data = BookListSerializer(books[start:end], many=True).data
        total = books.count()

        return Response({
            'code': 200,
            'msg': 'success',
            'data': {
                'list': books_data,
                'total': total,
                'page': page,
                'page_size': page_size
            }
        })

    def retrieve(self, request, pk=None):
        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookSerializer(book)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    def create(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        serializer = BookCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '创建成功', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return Response({'code': 400, 'msg': '创建失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookCreateSerializer(book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'code': 200, 'msg': '更新成功', 'data': serializer.data})
        return Response({'code': 400, 'msg': '更新失败', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response({'code': 404, 'msg': '图书不存在'}, status=status.HTTP_404_NOT_FOUND)

        book.delete()
        return Response({'code': 200, 'msg': '删除成功'})

    @action(detail=False, methods=['get'])
    def hot(self, request):
        books = Book.objects.filter(status=1, is_hot=True).order_by('-create_time')[:10]
        serializer = BookListSerializer(books, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['get'])
    def new(self, request):
        books = Book.objects.filter(status=1, is_new=True).order_by('-create_time')[:10]
        serializer = BookListSerializer(books, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['get'])
    def search(self, request):
        keyword = request.query_params.get('keyword', '')
        search_type = request.query_params.get('type', 'title')

        query = Q(status=1)

        if keyword:
            if search_type == 'title':
                query &= Q(title__icontains=keyword)
            elif search_type == 'author':
                query &= Q(author__icontains=keyword)
            elif search_type == 'isbn':
                query &= Q(isbn__icontains=keyword)
            elif search_type == 'category':
                query &= Q(category__name__icontains=keyword)
            else:
                query &= (Q(title__icontains=keyword) | Q(author__icontains=keyword) | Q(isbn__icontains=keyword))

        books = Book.objects.filter(query).order_by('-create_time')[:50]
        serializer = BookListSerializer(books, many=True)
        return Response({'code': 200, 'msg': 'success', 'data': serializer.data})

    @action(detail=False, methods=['post'])
    def batch(self, request):
        if request.user.role != 'admin':
            return Response({'code': 403, 'msg': '权限不足'}, status=status.HTTP_403_FORBIDDEN)

        serializer = BookBatchImportSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({'code': 400, 'msg': '参数错误', 'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        books_data = serializer.validated_data['books']
        success_count = 0
        fail_count = 0

        for book_data in books_data:
            try:
                Book.objects.create(**book_data)
                success_count += 1
            except Exception:
                fail_count += 1

        return Response({
            'code': 200,
            'msg': f'导入完成，成功{success_count}条，失败{fail_count}条',
            'data': {'success': success_count, 'fail': fail_count}
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def import_sample(self, request):
        categories = [
            {'name': '文学小说', 'sort': 1},
            {'name': '计算机技术', 'sort': 2},
            {'name': '历史传记', 'sort': 3},
            {'name': '经济管理', 'sort': 4},
            {'name': '艺术设计', 'sort': 5},
            {'name': '科学科普', 'sort': 6},
        ]

        category_map = {}
        for cat in categories:
            obj, _ = BookCategory.objects.get_or_create(name=cat['name'], defaults=cat)
            category_map[cat['name']] = obj

        books = [
            {'isbn': '9787532785041', 'title': '百年孤独', 'author': '加西亚·马尔克斯', 'publisher': '南海出版公司', 'publish_date': date(2011, 6, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '魔幻现实主义文学的代表作，描写了布恩迪亚家族七代人的传奇故事，以及马孔多镇的兴衰历程。', 'total_count': 5, 'available_count': 5, 'price': 55.00, 'location': 'A区-1排-001', 'status': 1, 'is_hot': True, 'is_new': False},
            {'isbn': '9787020129160', 'title': '红楼梦', 'author': '曹雪芹', 'publisher': '人民文学出版社', 'publish_date': date(2018, 7, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '中国古典四大名著之一，描写了贾宝玉、林黛玉、薛宝钗等人的爱情故事，以及贾府的兴衰。', 'total_count': 3, 'available_count': 3, 'price': 42.00, 'location': 'A区-1排-002', 'status': 1, 'is_hot': True, 'is_new': False},
            {'isbn': '9787115428577', 'title': 'Python编程：从入门到实践', 'author': 'Eric Matthes', 'publisher': '人民邮电出版社', 'publish_date': date(2020, 10, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': '一本针对所有层次Python读者的经典编程入门书籍，通过实际项目帮助读者掌握Python编程。', 'total_count': 8, 'available_count': 6, 'price': 89.00, 'location': 'B区-2排-001', 'status': 1, 'is_hot': True, 'is_new': True},
            {'isbn': '9787115316499', 'title': '深入理解计算机系统', 'author': 'Randal E.Bryant', 'publisher': '人民邮电出版社', 'publish_date': date(2016, 1, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': '从程序员的视角详细阐述计算机系统的本质概念，包括程序如何映射到系统上，以及程序如何执行。', 'total_count': 4, 'available_count': 2, 'price': 129.00, 'location': 'B区-2排-002', 'status': 1, 'is_hot': False, 'is_new': False},
            {'isbn': '9787508693225', 'title': '明朝那些事儿', 'author': '当年明月', 'publisher': '北京联合出版公司', 'publish_date': date(2017, 5, 1), 'category': category_map['历史传记'], 'cover_url': '', 'description': '以史料为基础，以年代和具体人物为主线，全景式展现明朝两百多年的历史。', 'total_count': 6, 'available_count': 4, 'price': 198.00, 'location': 'C区-3排-001', 'status': 1, 'is_hot': True, 'is_new': False},
            {'isbn': '9787535795338', 'title': '时间简史', 'author': '史蒂芬·霍金', 'publisher': '湖南科学技术出版社', 'publish_date': date(2010, 4, 1), 'category': category_map['科学科普'], 'cover_url': '', 'description': '探索时间和空间的核心秘密，是一本关于宇宙本性的最前沿知识的科普读物。', 'total_count': 4, 'available_count': 4, 'price': 55.00, 'location': 'F区-6排-001', 'status': 1, 'is_hot': True, 'is_new': False},
            {'isbn': '9787532779788', 'title': '小王子', 'author': '安托万·德·圣-埃克苏佩里', 'publisher': '上海文艺出版社', 'publish_date': date(2018, 1, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '一个来自小行星的小王子与飞行员之间的故事，探讨了爱、友谊和生命的意义。', 'total_count': 6, 'available_count': 5, 'price': 32.00, 'location': 'A区-1排-003', 'status': 1, 'is_hot': True, 'is_new': False},
            {'isbn': '9787111603746', 'title': '深度学习', 'author': 'Ian Goodfellow', 'publisher': '机械工业出版社', 'publish_date': date(2017, 8, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': '全面介绍深度学习的理论基础、实践方法和应用领域，是深度学习领域的权威教材。', 'total_count': 3, 'available_count': 1, 'price': 169.00, 'location': 'B区-2排-003', 'status': 1, 'is_hot': True, 'is_new': True},
        ]

        success_count = 0
        exist_count = 0

        for book_data in books:
            obj, created = Book.objects.get_or_create(isbn=book_data['isbn'], defaults=book_data)
            if created:
                success_count += 1
            else:
                exist_count += 1

        return Response({
            'code': 200,
            'msg': '示例数据导入完成',
            'data': {
                'categories_created': len(category_map),
                'books_created': success_count,
                'books_existed': exist_count
            }
        })

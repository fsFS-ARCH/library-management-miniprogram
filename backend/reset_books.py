import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.books.models import BookCategory, Book

print("正在检查和清理图书数据...")

# 清空现有图书数据
Book.objects.all().delete()
BookCategory.objects.all().delete()
print("已清空所有图书和分类数据")

print("\n正在创建图书分类...")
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
    obj, created = BookCategory.objects.get_or_create(name=cat['name'], defaults=cat)
    category_map[cat['name']] = obj
    print(f"  ✓ {cat['name']}")

print("\n正在创建图书数据...")
books = [
    {'isbn': '9787532785041', 'title': '百年孤独', 'author': '加西亚·马尔克斯', 'publisher': '南海出版公司', 'publish_date': date(2011, 6, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '魔幻现实主义文学的代表作', 'total_count': 5, 'available_count': 5, 'price': 55.00, 'location': 'A区-1排-001', 'status': 1, 'is_hot': True, 'is_new': False},
    {'isbn': '9787020129160', 'title': '红楼梦', 'author': '曹雪芹', 'publisher': '人民文学出版社', 'publish_date': date(2018, 7, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '中国古典四大名著之一', 'total_count': 3, 'available_count': 3, 'price': 42.00, 'location': 'A区-1排-002', 'status': 1, 'is_hot': True, 'is_new': False},
    {'isbn': '9787115428577', 'title': 'Python编程', 'author': 'Eric Matthes', 'publisher': '人民邮电出版社', 'publish_date': date(2020, 10, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': 'Python入门经典', 'total_count': 8, 'available_count': 6, 'price': 89.00, 'location': 'B区-2排-001', 'status': 1, 'is_hot': True, 'is_new': True},
    {'isbn': '9787115316499', 'title': '深入理解计算机系统', 'author': 'Randal E.Bryant', 'publisher': '人民邮电出版社', 'publish_date': date(2016, 1, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': '计算机系统经典教材', 'total_count': 4, 'available_count': 2, 'price': 129.00, 'location': 'B区-2排-002', 'status': 1, 'is_hot': False, 'is_new': False},
    {'isbn': '9787508693225', 'title': '明朝那些事儿', 'author': '当年明月', 'publisher': '北京联合出版公司', 'publish_date': date(2017, 5, 1), 'category': category_map['历史传记'], 'cover_url': '', 'description': '明朝历史通俗读物', 'total_count': 6, 'available_count': 4, 'price': 198.00, 'location': 'C区-3排-001', 'status': 1, 'is_hot': True, 'is_new': False},
    {'isbn': '9787535795338', 'title': '时间简史', 'author': '史蒂芬·霍金', 'publisher': '湖南科学技术出版社', 'publish_date': date(2010, 4, 1), 'category': category_map['科学科普'], 'cover_url': '', 'description': '宇宙科普经典', 'total_count': 4, 'available_count': 4, 'price': 55.00, 'location': 'F区-6排-001', 'status': 1, 'is_hot': True, 'is_new': False},
    {'isbn': '9787532779788', 'title': '小王子', 'author': '安托万·德·圣-埃克苏佩里', 'publisher': '上海文艺出版社', 'publish_date': date(2018, 1, 1), 'category': category_map['文学小说'], 'cover_url': '', 'description': '经典童话故事', 'total_count': 6, 'available_count': 5, 'price': 32.00, 'location': 'A区-1排-003', 'status': 1, 'is_hot': True, 'is_new': False},
    {'isbn': '9787111603746', 'title': '深度学习', 'author': 'Ian Goodfellow', 'publisher': '机械工业出版社', 'publish_date': date(2017, 8, 1), 'category': category_map['计算机技术'], 'cover_url': '', 'description': '深度学习权威教材', 'total_count': 3, 'available_count': 1, 'price': 169.00, 'location': 'B区-2排-003', 'status': 1, 'is_hot': True, 'is_new': True},
]

for book_data in books:
    obj = Book.objects.create(**book_data)
    print(f"  ✓ {book_data['title']}")

print(f"\n✅ 数据导入完成！")
print(f"📚 图书分类: {len(category_map)} 个")
print(f"📖 图书: {len(books)} 本")
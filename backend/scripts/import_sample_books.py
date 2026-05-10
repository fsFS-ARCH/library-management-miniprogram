import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.books.models import BookCategory, Book

print("正在创建图书分类...")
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
    print(f"{'创建' if created else '已存在'}分类: {cat['name']}")

print("\n正在创建图书数据...")
books = [
    {
        'isbn': '9787532785041',
        'title': '百年孤独',
        'author': '加西亚·马尔克斯',
        'publisher': '南海出版公司',
        'publish_date': date(2011, 6, 1),
        'category': category_map['文学小说'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=book%20cover%20magic%20realism%20novel%20latin%20america&image_size=portrait_4_3',
        'description': '《百年孤独》是魔幻现实主义文学的代表作，描写了布恩迪亚家族七代人的传奇故事，以及马孔多镇的兴衰历程。',
        'total_count': 5,
        'available_count': 5,
        'price': 55.00,
        'location': 'A区-1排-001',
        'is_hot': True,
        'is_new': False
    },
    {
        'isbn': '9787020129160',
        'title': '红楼梦',
        'author': '曹雪芹',
        'publisher': '人民文学出版社',
        'publish_date': date(2018, 7, 1),
        'category': category_map['文学小说'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=chinese%20classical%20literature%20book%20cover%20traditional&image_size=portrait_4_3',
        'description': '中国古典四大名著之一，描写了贾宝玉、林黛玉、薛宝钗等人的爱情故事，以及贾府的兴衰。',
        'total_count': 3,
        'available_count': 3,
        'price': 42.00,
        'location': 'A区-1排-002',
        'is_hot': True,
        'is_new': False
    },
    {
        'isbn': '9787115428577',
        'title': 'Python编程：从入门到实践',
        'author': 'Eric Matthes',
        'publisher': '人民邮电出版社',
        'publish_date': date(2020, 10, 1),
        'category': category_map['计算机技术'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=python%20programming%20book%20cover%20coding%20technology&image_size=portrait_4_3',
        'description': '一本针对所有层次Python读者的经典编程入门书籍，通过实际项目帮助读者掌握Python编程。',
        'total_count': 8,
        'available_count': 6,
        'price': 89.00,
        'location': 'B区-2排-001',
        'is_hot': True,
        'is_new': True
    },
    {
        'isbn': '9787115316499',
        'title': '深入理解计算机系统',
        'author': 'Randal E.Bryant',
        'publisher': '人民邮电出版社',
        'publish_date': date(2016, 1, 1),
        'category': category_map['计算机技术'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=computer%20systems%20textbook%20cover%20technology&image_size=portrait_4_3',
        'description': '从程序员的视角详细阐述计算机系统的本质概念，包括程序如何映射到系统上，以及程序如何执行。',
        'total_count': 4,
        'available_count': 2,
        'price': 129.00,
        'location': 'B区-2排-002',
        'is_hot': False,
        'is_new': False
    },
    {
        'isbn': '9787508693225',
        'title': '明朝那些事儿',
        'author': '当年明月',
        'publisher': '北京联合出版公司',
        'publish_date': date(2017, 5, 1),
        'category': category_map['历史传记'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=chinese%20history%20ming%20dynasty%20book%20cover&image_size=portrait_4_3',
        'description': '以史料为基础，以年代和具体人物为主线，全景式展现明朝两百多年的历史。',
        'total_count': 6,
        'available_count': 4,
        'price': 198.00,
        'location': 'C区-3排-001',
        'is_hot': True,
        'is_new': False
    },
    {
        'isbn': '9787111407010',
        'title': '经济学原理',
        'author': '曼昆',
        'publisher': '机械工业出版社',
        'publish_date': date(2015, 7, 1),
        'category': category_map['经济管理'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=economics%20textbook%20cover%20professional&image_size=portrait_4_3',
        'description': '经济学领域最受欢迎的教科书之一，以其简洁的文风和清晰的表述著称。',
        'total_count': 5,
        'available_count': 3,
        'price': 89.00,
        'location': 'D区-4排-001',
        'is_hot': False,
        'is_new': False
    },
    {
        'isbn': '9787515354169',
        'title': '设计心理学',
        'author': '唐纳德·诺曼',
        'publisher': '中信出版社',
        'publish_date': date(2015, 10, 1),
        'category': category_map['艺术设计'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=design%20psychology%20book%20cover%20creative&image_size=portrait_4_3',
        'description': '讲述设计的原则和心理学在设计中的应用，是设计师必读的经典之作。',
        'total_count': 3,
        'available_count': 2,
        'price': 68.00,
        'location': 'E区-5排-001',
        'is_hot': False,
        'is_new': False
    },
    {
        'isbn': '9787535795338',
        'title': '时间简史',
        'author': '史蒂芬·霍金',
        'publisher': '湖南科学技术出版社',
        'publish_date': date(2010, 4, 1),
        'category': category_map['科学科普'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=cosmos%20universe%20science%20book%20cover&image_size=portrait_4_3',
        'description': '探索时间和空间的核心秘密，是一本关于宇宙本性的最前沿知识的科普读物。',
        'total_count': 4,
        'available_count': 4,
        'price': 55.00,
        'location': 'F区-6排-001',
        'is_hot': True,
        'is_new': False
    },
    {
        'isbn': '9787532779788',
        'title': '小王子',
        'author': '安托万·德·圣-埃克苏佩里',
        'publisher': '上海文艺出版社',
        'publish_date': date(2018, 1, 1),
        'category': category_map['文学小说'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=little%20prince%20fairy%20tale%20book%20cover%20dreamy&image_size=portrait_4_3',
        'description': '一个来自小行星的小王子与飞行员之间的故事，探讨了爱、友谊和生命的意义。',
        'total_count': 6,
        'available_count': 5,
        'price': 32.00,
        'location': 'A区-1排-003',
        'is_hot': True,
        'is_new': False
    },
    {
        'isbn': '9787111603746',
        'title': '深度学习',
        'author': 'Ian Goodfellow',
        'publisher': '机械工业出版社',
        'publish_date': date(2017, 8, 1),
        'category': category_map['计算机技术'],
        'cover_url': 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=deep%20learning%20AI%20neural%20network%20book%20cover&image_size=portrait_4_3',
        'description': '全面介绍深度学习的理论基础、实践方法和应用领域，是深度学习领域的权威教材。',
        'total_count': 3,
        'available_count': 1,
        'price': 169.00,
        'location': 'B区-2排-003',
        'is_hot': True,
        'is_new': True
    }
]

success_count = 0
exist_count = 0

for book_data in books:
    try:
        obj, created = Book.objects.get_or_create(isbn=book_data['isbn'], defaults=book_data)
        if created:
            print(f"创建图书: {book_data['title']}")
            success_count += 1
        else:
            print(f"已存在: {book_data['title']}")
            exist_count += 1
    except Exception as e:
        print(f"创建失败 {book_data['title']}: {e}")

print(f"\n✅ 数据导入完成！")
print(f"📚 新增图书: {success_count} 本")
print(f"📖 已存在图书: {exist_count} 本")
print(f"📍 图书分类: {len(category_map)} 个")
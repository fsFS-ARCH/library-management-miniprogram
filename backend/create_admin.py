import os
import sys
import django

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.users.models import User

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'
ADMIN_REAL_NAME = '系统管理员'

if User.objects.filter(username=ADMIN_USERNAME).exists():
    print(f'管理员账号 "{ADMIN_USERNAME}" 已存在，跳过创建')
else:
    user = User.objects.create_superuser(
        username=ADMIN_USERNAME,
        password=ADMIN_PASSWORD,
        real_name=ADMIN_REAL_NAME,
        role='admin',
    )
    print(f'管理员账号创建成功！')
    print(f'  用户名: {ADMIN_USERNAME}')
    print(f'  密码: {ADMIN_PASSWORD}')
    print(f'  角色: 管理员')

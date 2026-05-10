import requests
import json

url = 'http://localhost:8000/api/books/import_sample/'

try:
    response = requests.post(url)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
except requests.exceptions.ConnectionError:
    print("错误：无法连接到服务器")
    print("请确保 Django 服务器正在运行：python manage.py runserver")
except Exception as e:
    print(f"错误：{e}")
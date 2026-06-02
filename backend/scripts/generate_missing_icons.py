from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = r'e:\book_manage_system\miniprogram\library_user\assets'
ICONS_DIR = os.path.join(OUTPUT_DIR, 'icons')
IMAGES_DIR = os.path.join(OUTPUT_DIR, 'images')


def create_logo():
    size = 280
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle([0, 0, size - 1, size - 1], radius=50, fill=(25, 137, 250))

    book_left = 60
    book_right = 220
    book_top = 50
    book_bottom = 190
    spine_x = 140

    draw.rectangle([book_left, book_top, spine_x - 4, book_bottom], fill=(255, 255, 255, 230))
    draw.rectangle([spine_x + 4, book_top, book_right, book_bottom], fill=(240, 248, 255, 230))
    draw.line([(spine_x, book_top), (spine_x, book_bottom)], fill=(200, 220, 240), width=6)

    for i in range(5):
        y = book_top + 25 + i * 28
        line_w = 40 + (i % 3) * 10
        draw.rectangle([book_left + 15, y, book_left + 15 + line_w, y + 5], fill=(25, 137, 250, 120))
        draw.rectangle([spine_x + 15, y, spine_x + 15 + line_w + 10, y + 5], fill=(25, 137, 250, 120))

    pages_y = book_bottom
    for i in range(4):
        draw.arc([book_left + 10 + i * 3, pages_y, book_right - 10 - i * 3, pages_y + 30],
                 0, 180, fill=(255, 255, 255, 150 - i * 30), width=2)

    try:
        font = ImageFont.truetype("arial.ttf", 42)
    except Exception:
        font = ImageFont.load_default()
    draw.text((size // 2, 230), "LIBRARY", fill=(255, 255, 255), font=font, anchor="mm")

    img.save(os.path.join(IMAGES_DIR, 'logo.png'))
    print('  生成 logo.png')


def create_phone_icon():
    size = 80
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    phone_left = 22
    phone_right = 58
    phone_top = 8
    phone_bottom = 72

    draw.rounded_rectangle([phone_left, phone_top, phone_right, phone_bottom],
                           radius=10, outline=(153, 153, 153), width=3)
    draw.rounded_rectangle([phone_left + 3, phone_top + 10, phone_right - 3, phone_bottom - 14],
                           radius=2, fill=(153, 153, 153, 40))

    draw.line([(phone_left + 3, phone_top + 8), (phone_right - 3, phone_top + 8)],
              fill=(153, 153, 153), width=2)
    draw.ellipse([36, phone_top + 3, 44, phone_top + 7], fill=(153, 153, 153))

    draw.rounded_rectangle([34, phone_bottom - 12, 46, phone_bottom - 4],
                           radius=4, fill=(153, 153, 153))

    img.save(os.path.join(ICONS_DIR, 'phone.png'))
    print('  生成 phone.png')


def create_shield_icon():
    size = 80
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = 40, 40
    points = [
        (cx, 8),
        (68, 20),
        (65, 50),
        (cx, 72),
        (15, 50),
        (12, 20),
    ]
    draw.polygon(points, fill=(153, 153, 153, 60), outline=(153, 153, 153), width=3)

    check_points = [
        (28, 40),
        (36, 50),
        (54, 28),
    ]
    draw.line(check_points, fill=(25, 137, 250), width=5)

    img.save(os.path.join(ICONS_DIR, 'shield.png'))
    print('  生成 shield.png')


print('正在生成缺失的图标...')
create_logo()
create_phone_icon()
create_shield_icon()
print('\n✅ 图标生成完成！')

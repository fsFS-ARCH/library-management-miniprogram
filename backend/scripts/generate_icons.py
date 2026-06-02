import os
import math
from PIL import Image, ImageDraw, ImageFont

RENDER_SIZE = 324
OUTPUT_SIZE = 81
COVER_W, COVER_H = 200, 280

PROJECT_ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
USER_DIR = os.path.join(PROJECT_ROOT, 'miniprogram', 'library_user', 'assets')
ADMIN_DIR = os.path.join(PROJECT_ROOT, 'miniprogram', 'library_admin', 'assets')


def get_font(size=36):
    font_paths = [
        'C:/Windows/Fonts/msyh.ttc',
        'C:/Windows/Fonts/simhei.ttf',
        'C:/Windows/Fonts/arial.ttf',
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_icon(draw, icon_type, color, size):
    cx, cy = size // 2, size // 2
    r = size // 4
    lw = max(size // 27, 2)

    if icon_type == 'announcement':
        draw.rounded_rectangle([cx - r, cy - r - 4, cx + r, cy + r - 4], radius=r // 5, fill=color)
        draw.polygon([(cx - lw * 2, cy + r - 4), (cx + lw * 2, cy + r - 4), (cx, cy + r + lw * 4)], fill=color)
        for yy in range(cy - r + r // 3, cy + r - r // 2, r // 3):
            draw.line([(cx - r + r // 4, yy), (cx + r - r // 4, yy)], fill='white', width=lw)

    elif icon_type == 'category':
        gap = r // 6
        box = (2 * r - 2 * gap) // 3
        for i in range(3):
            for j in range(3):
                x = cx - r + gap + j * (box + gap)
                y = cy - r + gap + i * (box + gap)
                draw.rounded_rectangle([x, y, x + box, y + box], radius=box // 5, fill=color)

    elif icon_type == 'drift':
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        draw.ellipse([cx - r + lw * 3, cy - r + lw * 3, cx + r - lw * 3, cy + r - lw * 3], fill='white')
        draw.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3], fill=color)

    elif icon_type == 'edit':
        draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 5, outline=color, width=lw + 1)
        draw.line([(cx - r + r // 3, cy), (cx + r - r // 3, cy)], fill=color, width=lw)
        draw.line([(cx, cy - r + r // 3), (cx, cy + r - r // 3)], fill=color, width=lw)

    elif icon_type == 'favorite':
        pts = []
        for i in range(5):
            angle = math.radians(-90 + i * 72)
            pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle) - 2))
            angle2 = math.radians(-90 + i * 72 + 36)
            pts.append((cx + r * 0.4 * math.cos(angle2), cy + r * 0.4 * math.sin(angle2) - 2))
        draw.polygon(pts, fill=color)

    elif icon_type == 'feedback':
        draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r - r // 4], radius=r // 5, fill=color)
        draw.polygon([(cx - lw * 3, cy + r - r // 4), (cx + lw * 3, cy + r - r // 4), (cx, cy + r + lw * 2)], fill=color)
        dot_r = r // 6
        for dx in [-r // 2, 0, r // 2]:
            draw.ellipse([cx + dx - dot_r, cy - r + r // 3 - dot_r, cx + dx + dot_r, cy - r + r // 3 + dot_r], fill='white')

    elif icon_type == 'lock':
        body_top = cy - r // 6
        draw.rounded_rectangle([cx - r + lw, body_top, cx + r - lw, cy + r], radius=r // 6, fill=color)
        arc_r = r - lw * 2
        draw.arc([cx - arc_r, cy - r - r // 6, cx + arc_r, body_top + r // 3], start=180, end=0, fill=color, width=lw + 2)
        keyhole_r = r // 5
        draw.ellipse([cx - keyhole_r, cy + r // 6, cx + keyhole_r, cy + r // 6 + keyhole_r * 2], fill='white')

    elif icon_type == 'logout':
        draw.rounded_rectangle([cx - r, cy - r + r // 4, cx + r // 4, cy + r - r // 4], radius=r // 6, outline=color, width=lw + 1)
        arrow_x = cx + r // 4
        draw.polygon([(arrow_x, cy - r // 3), (cx + r + r // 6, cy), (arrow_x, cy + r // 3)], fill=color)
        draw.line([(arrow_x, cy), (cx + r, cy)], fill=color, width=lw + 1)

    elif icon_type == 'loss':
        draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 5, outline=color, width=lw + 2)
        draw.line([(cx - r + r // 3, cy - r + r // 3), (cx + r - r // 3, cy + r - r // 3)], fill=color, width=lw + 1)
        draw.line([(cx + r - r // 3, cy - r + r // 3), (cx - r + r // 3, cy + r - r // 3)], fill=color, width=lw + 1)

    elif icon_type == 'notification':
        bell_top = cy - r
        bell_bot = cy + r - r // 3
        draw.ellipse([cx - r + r // 6, bell_top, cx + r - r // 6, bell_bot + r // 3], fill=color)
        draw.rectangle([cx - r + r // 3, bell_bot - r // 6, cx + r - r // 3, bell_bot], fill=color)
        draw.ellipse([cx - r // 4, bell_bot, cx + r // 4, bell_bot + r // 3], fill=color)
        dot_r = r // 8
        draw.ellipse([cx - r + r // 4 - dot_r, bell_top + r // 5 - dot_r, cx - r + r // 4 + dot_r, bell_top + r // 5 + dot_r], fill='white')

    elif icon_type == 'notification-new':
        bell_top = cy - r
        bell_bot = cy + r - r // 3
        draw.ellipse([cx - r + r // 6, bell_top, cx + r - r // 6, bell_bot + r // 3], fill=color)
        draw.rectangle([cx - r + r // 3, bell_bot - r // 6, cx + r - r // 3, bell_bot], fill=color)
        draw.ellipse([cx - r // 4, bell_bot, cx + r // 4, bell_bot + r // 3], fill=color)
        badge_r = r // 3
        draw.ellipse([cx + r // 2, bell_top - badge_r // 2, cx + r // 2 + badge_r * 2, bell_top + badge_r * 3 // 2], fill='#f56c6c')

    elif icon_type == 'rules':
        draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 6, fill=color)
        for i, yy in enumerate(range(cy - r + r // 3, cy + r - r // 4, r // 3)):
            draw.line([(cx - r + r // 4, yy), (cx + r - r // 4, yy)], fill='white', width=lw)

    elif icon_type == 'wechat':
        g1_r = r * 2 // 3
        g2_r = r // 2
        draw.ellipse([cx - g1_r - r // 4, cy - g1_r, cx + g1_r - r // 4, cy + g1_r], fill='#07c160')
        draw.ellipse([cx - g2_r + r // 4, cy - g2_r + r // 3, cx + g2_r + r // 4, cy + g2_r + r // 3], fill='#07c160')
        dot_r = r // 8
        for dx in [-r // 3, r // 6]:
            draw.ellipse([cx - r // 4 + dx - dot_r, cy - dot_r, cx - r // 4 + dx + dot_r, cy + dot_r], fill='white')
        for dx in [r // 6, r // 2]:
            draw.ellipse([cx + r // 6 + dx - dot_r, cy + r // 3 - dot_r, cx + r // 6 + dx + dot_r, cy + r // 3 + dot_r], fill='white')

    elif icon_type == 'borrow':
        draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r - r // 5], radius=r // 5, fill=color)
        draw.rectangle([cx - r + r // 4, cy - r + r // 4, cx + r - r // 4, cy + r - r // 2], fill='white')
        draw.line([(cx - r + r // 3, cy - r + r // 2), (cx + r - r // 3, cy - r + r // 2)], fill=color, width=lw)
        draw.line([(cx - r + r // 3, cy - r + r * 2 // 3), (cx + r - r // 3, cy - r + r * 2 // 3)], fill=color, width=lw)
        draw.polygon([(cx - lw * 2, cy + r - r // 5), (cx + lw * 2, cy + r - r // 5), (cx, cy + r + lw * 2)], fill=color)


def create_icon(icon_type, color, filepath):
    img = Image.new('RGBA', (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw_icon(draw, icon_type, color, RENDER_SIZE)
    img = img.resize((OUTPUT_SIZE, OUTPUT_SIZE), Image.LANCZOS)
    img.save(filepath, 'PNG')


def create_default_cover(filepath):
    img = Image.new('RGB', (COVER_W, COVER_H), '#f0f2f5')
    draw = ImageDraw.Draw(img)
    draw.rectangle([8, 8, COVER_W - 8, COVER_H - 8], outline='#dcdfe6', width=2)
    font = get_font(48)
    draw.text((COVER_W // 2, COVER_H // 2 - 30), '📚', fill='#909399', anchor='mm', font=font)
    small_font = get_font(20)
    draw.text((COVER_W // 2, COVER_H // 2 + 30), '暂无封面', fill='#909399', anchor='mm', font=small_font)
    img.save(filepath, 'PNG')


ICONS = {
    'announcement': ('#409eff', '#66b1ff'),
    'category': ('#909399', '#a6a9ad'),
    'drift': ('#e6a23c', '#ebb563'),
    'edit': ('#409eff', '#66b1ff'),
    'favorite': ('#909399', '#f56c6c'),
    'favorite-active': ('#f56c6c', '#f56c6c'),
    'feedback': ('#67c23a', '#85ce61'),
    'lock': ('#909399', '#409eff'),
    'logout': ('#909399', '#f56c6c'),
    'loss': ('#f56c6c', '#f78989'),
    'notification': ('#909399', '#409eff'),
    'notification-new': ('#409eff', '#409eff'),
    'rules': ('#409eff', '#66b1ff'),
    'wechat': ('#07c160', '#07c160'),
    'borrow': ('#e6a23c', '#ebb563'),
}

BROKEN_ICONS = [
    'announcement', 'category', 'drift', 'edit', 'favorite', 'favorite-active',
    'feedback', 'lock', 'logout', 'loss', 'notification', 'notification-new',
    'rules', 'wechat',
]

print('正在生成图标...')

for icon_name, (normal_color, active_color) in ICONS.items():
    for base_dir in [USER_DIR, ADMIN_DIR]:
        icons_dir = os.path.join(base_dir, 'icons')
        os.makedirs(icons_dir, exist_ok=True)

        if icon_name in BROKEN_ICONS:
            if not icon_name.endswith('-active'):
                normal_path = os.path.join(icons_dir, f'{icon_name}.png')
                create_icon(icon_name, normal_color, normal_path)
                print(f'  生成: {os.path.basename(normal_path)}')

            active_name = f'{icon_name}-active'
            if active_name in ICONS:
                active_path = os.path.join(icons_dir, f'{active_name}.png')
                create_icon(icon_name, active_color, active_path)
                print(f'  生成: {os.path.basename(active_path)}')

admin_borrow_path = os.path.join(ADMIN_DIR, 'icons', 'borrow.png')
admin_borrow_active_path = os.path.join(ADMIN_DIR, 'icons', 'borrow-active.png')
create_icon('borrow', '#e6a23c', admin_borrow_path)
create_icon('borrow', '#ebb563', admin_borrow_active_path)
print(f'  生成: borrow.png (admin)')
print(f'  生成: borrow-active.png (admin)')

print('\n正在生成默认封面占位图...')
for base_dir in [USER_DIR, ADMIN_DIR]:
    images_dir = os.path.join(base_dir, 'images')
    os.makedirs(images_dir, exist_ok=True)
    cover_path = os.path.join(images_dir, 'book-cover.png')
    create_default_cover(cover_path)
    print(f'  生成: {cover_path}')

print('\n✅ 图标和封面占位图生成完成！')

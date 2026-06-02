import os
import sys
import argparse
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from apps.books.models import BookCategory, Book

COVER_API = 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image'


def cover_url(prompt):
    return f'{COVER_API}?prompt={quote(prompt)}&image_size=portrait_4_3'


CATEGORY_ICONS = {
    '文学小说': cover_url('literature category icon, open book with quill pen, flowing ink, warm amber and cream, elegant literary symbol'),
    '计算机技术': cover_url('technology category icon, circuit board pattern, digital nodes, electric blue and silver, modern tech symbol'),
    '历史传记': cover_url('history category icon, ancient scroll with compass, vintage map texture, warm brown and gold, scholarly symbol'),
    '经济管理': cover_url('business category icon, rising chart with gears, professional green and navy, management symbol'),
    '艺术设计': cover_url('art category icon, painter palette with brush, creative splashes, vibrant rainbow colors, artistic symbol'),
    '科学科普': cover_url('science category icon, atom with orbiting electrons, starfield background, purple and cyan, scientific symbol'),
    '哲学思想': cover_url('philosophy category icon, Greek column with owl, marble texture, deep blue and gold, wisdom symbol'),
    '心理学': cover_url('psychology category icon, brain with connection paths, calm teal waves, mind and wellness symbol'),
    '儿童文学': cover_url('children literature category icon, storybook with stars, rainbow arc, playful warm colors, joyful reading symbol'),
}

BOOK_COVER_PROMPTS = {
    '百年孤独': 'vintage book cover design, magical realism, solitary figure under golden butterflies, Macondo village silhouette, warm amber and emerald tones, ornate border, literary masterpiece',
    '红楼梦': 'elegant Chinese classical book cover, red lacquer gate with jade handles, peony blossoms, gold filigree border, ink wash mountain mist, crimson and gold palette, traditional Chinese art style',
    'Python编程：从入门到实践': 'modern programming book cover, Python logo in glowing blue code, cascading syntax on dark background, neon circuit traces, tech blue and yellow accent, clean geometric layout',
    '深入理解计算机系统': 'technical textbook cover, layered computer architecture diagram, binary streams, processor blueprint, deep navy and electric blue, precise grid layout, authoritative engineering aesthetic',
    '明朝那些事儿': 'historical narrative book cover, Ming Dynasty imperial palace, golden dragon motif, red seal stamp, ancient scroll texture, vermilion and gold, dramatic Chinese historical painting',
    '时间简史': 'cosmic book cover design, swirling galaxy with clock hands, spacetime curvature visualization, deep indigo and starlight white, elegant scientific illustration',
    '小王子': 'dreamy book cover, small boy on tiny planet with rose, golden wheat field below, watercolor illustration style, soft pastel sky with stars, whimsical French literary classic',
    '深度学习': 'AI textbook cover, glowing neural network layers, abstract brain with digital synapses, deep purple and cyan, mathematical notation overlay, cutting-edge technology aesthetic',
    '经济学原理': 'professional economics textbook cover, supply demand curves in gold, market graph with rising arrow, forest green and cream, classical column motif, authoritative academic design',
    '设计心理学': 'creative design book cover, everyday objects reimagined, door handle and teapot silhouette, warm orange and teal, minimalist Bauhaus style, cognitive design thinking',
    '活着': 'poignant literary cover, lone figure walking through vast golden wheat field at sunset, rural China landscape, warm earth tones, ink wash painting style, contemplative mood',
    '围城': 'vintage Chinese literature cover, walled city silhouette, figure trapped between two doors, sepia and muted blue, 1940s Shanghai atmosphere, classical Chinese modernism',
    '解忧杂货店': 'warm Japanese novel cover, cozy storefront glowing at night, mailbox with letters, warm amber light, starry sky above, nostalgic Japanese illustration, magical realism',
    '三体': 'epic sci-fi book cover, three suns in alien sky, massive spacecraft armada, dark cosmic void, metallic silver and deep red, hard science fiction aesthetic, dramatic space opera',
    '平凡的世界': 'Chinese literary cover, vast loess plateau landscape, two brothers standing on yellow earth, wheat fields stretching to horizon, warm ochre and sky blue, realist painting style',
    '白夜行': 'dark mystery novel cover, two silhouettes walking under pale sun, long shadows on empty street, noir atmosphere, black and white with cold blue accent, Japanese thriller aesthetic',
    '追风筝的人': 'emotional novel cover, colorful kite flying over Kabul rooftops, golden sky with falling snow, boy running below, warm amber and sky blue, Middle Eastern landscape painting',
    '挪威的森林': 'literary fiction cover, dense green forest with path, autumn leaves falling, melancholic atmosphere, muted green and brown, Japanese minimalist aesthetic, wistful mood',
    '骆驼祥子': 'classic Chinese literature cover, old Beijing hutong street, rickshaw puller silhouette against sunset, warm earth tones, traditional Chinese painting, social realism',
    'JavaScript高级程序设计': 'professional web dev book cover, JavaScript golden logo, browser rendering engine diagram, modern gradient from yellow to orange, code snippets overlay, cutting-edge tech design',
    '算法导论': 'academic textbook cover, binary tree and sorting visualization, mathematical proof notation, forest green and white, structured geometric layout, MIT Press classic style',
    '设计模式：可复用面向对象软件的基础': 'software engineering book cover, 23 geometric pattern tiles arranged in grid, abstract UML diagrams, navy blue and silver, structured engineering aesthetic, Gang of Four tribute',
    '数据结构与算法分析': 'computer science textbook cover, red-black tree visualization, graph traversal animation, teal and dark blue, algorithm flowchart overlay, academic precision design',
    '机器学习': 'ML textbook cover, watermelon slice with data points, decision tree growing from circuit board, fresh green and pink, Chinese AI education classic, playful yet academic',
    'Docker技术入门与实战': 'container tech book cover, Docker whale carrying containers, cloud infrastructure diagram, ocean blue and white, microservices architecture, modern DevOps aesthetic',
    '人类简史': 'ambitious history book cover, evolution from ape to modern human, cave paintings to skyscrapers, earth tone palette, panoramic timeline, sweeping historical narrative',
    '未来简史': 'futuristic book cover, digital human silhouette with data streams, biotech and AI fusion, electric blue and gold, transhumanist vision, speculative future design',
    '万历十五年': 'Chinese history book cover, Ming Dynasty court scene, imperial throne room, yellow silk scroll, red seal and calligraphy, scholarly historical analysis',
    '苏东坡传': 'biography cover, Chinese scholar poet under moonlight, bamboo and ink painting, rice wine cup, elegant ink wash style, jade green and charcoal, literary portrait',
    '史蒂夫·乔布斯传': 'iconic biography cover, minimalist silhouette portrait, Apple logo outline, black turtleneck reference, stark black and white with silver accent, revolutionary design aesthetic',
    '枪炮、病菌与钢铁': 'ambitious history book cover, world map with civilization spread, rifles and wheat overlay, ancient and modern juxtaposition, earth tones with metallic accents, sweeping narrative',
    '原则': 'business leadership book cover, geometric principles diagram, concentric circles and arrows, navy and gold, structured decision framework, authoritative corporate design',
    '从0到1': 'startup innovation book cover, bold zero transforming to one, minimalist arrow from nothing to creation, black and white with electric green accent, disruptive thinking aesthetic',
    '思考，快与慢': 'psychology book cover, dual brain illustration, lightning bolt and turtle, system one and system two, warm and cool color split, cognitive science design',
    '影响力': 'social psychology book cover, interconnected people network, persuasion arrows and levers, deep red and charcoal, power dynamics visualization, compelling design',
    '创新者的窘境': 'business strategy book cover, broken chain with new link, disruption wave pattern, steel blue and orange, corporate innovation paradox, analytical design',
    '写给大家看的设计书': 'accessible design book cover, four design principles illustrated, colorful layout examples, playful typography, warm and inviting, Robin Williams design education',
    '配色设计原理': 'color theory book cover, vibrant color wheel spectrum, paint swatches in gradient, rainbow palette arrangement, vivid and saturated, professional color education',
    '艺术的故事': 'art history book cover, classical Greek sculpture merging into modern art, museum gallery perspective, warm gold and deep burgundy, Gombrich masterpiece tribute',
    'UI设计黄金法则': 'UI design book cover, mobile app interface mockups, clean wireframe elements, modern gradient purple to blue, user experience icons, professional design reference',
    '上帝掷骰子吗': 'quantum physics book cover, Schrodinger cat in superposition, wave function collapse, double slit experiment, quantum indigo and electric violet, mind-bending science',
    '自私的基因': 'evolutionary biology book cover, DNA double helix with survival motifs, gene replication visualization, deep green and biological amber, Richard Dawkins classic',
    '万物简史': 'popular science book cover, earth from space with scientific instruments, atom to universe scale, warm and inviting colors, humorous science illustration, Bill Bryson style',
    '果壳中的宇宙': 'cosmology book cover, universe contained in walnut shell, multidimensional space visualization, cosmic purple and starlight, elegant physics',
    '苏菲的世界': 'philosophy novel cover, young girl looking at Greek ruins under starry sky, philosophical symbols floating, midnight blue and gold, magical philosophical journey',
    '理想国': 'classical philosophy book cover, Plato silhouette with Greek columns, golden ratio overlay, marble texture, deep blue and gold, timeless philosophical masterpiece',
    '中国哲学简史': 'Chinese philosophy cover, ink painting of sage on mountain, yin yang symbol, bamboo and pine, jade green and charcoal, scholarly wisdom tradition',
    '西方哲学史': 'philosophy book cover, Parthenon to modern thinker timeline, marble busts and books, burgundy and cream, Bertrand Russell masterpiece, intellectual heritage',
    '存在与时间': 'existential philosophy cover, abstract clock dissolving into void, shadow figure in temporal dimension, charcoal and midnight blue, Heidegger masterpiece, profound depth',
    '乌合之众': 'social psychology book cover, faceless crowd in formation, individual versus mass, red and grey dramatic contrast, Le Bon classic, group dynamics visualization',
    '自卑与超越': 'individual psychology cover, person climbing mountain at sunrise, overcoming shadow, warm sunrise orange and blue, Adler psychology, inspirational growth',
    '梦的解析': 'psychoanalysis book cover, surreal dreamscape with floating objects, half-open eye, night blue and silver, Freud masterpiece, unconscious mind exploration',
    '社会心理学': 'social psychology textbook cover, diverse people in social interaction, connection lines and nodes, teal and warm grey, academic rigor, Myers classic edition',
    '被讨厌的勇气': 'Adlerian psychology cover, person walking confidently toward light, warm golden glow, minimalist Japanese aesthetic, philosophical dialogue, freedom and courage',
    '夏洛的网': "children's classic cover, spider weaving web with words, piglet in barn doorway, farm meadow, soft watercolor illustration, warm and tender, E.B. White classic",
    '窗边的小豆豆': "children's book cover, cheerful girl at school window, barrow school building, cherry blossoms, warm pastel colors, Japanese illustration style, nostalgic education",
    '哈利·波特与魔法石': 'fantasy book cover, boy wizard on train platform, Hogwarts castle silhouette, magic wand sparks, deep purple and gold, enchanting magical world, J.K. Rowling classic',
    '安徒生童话': "fairy tale collection cover, little mermaid on rock, snow queen palace, nightingale in tree, dreamy watercolor style, soft blue and gold, classic Danish stories",
    '格林童话': 'fairy tale book cover, enchanted forest with cottage, woodland creatures, Brothers Grimm tribute, deep forest green and amber, dark fairy tale atmosphere, German folklore',
    '草房子': 'Chinese children literature cover, thatched house by reed marsh, boy running through reeds, golden sunset, warm earth tones, Cao Wenxuan masterpiece, rural childhood',
}


def main():
    parser = argparse.ArgumentParser(description='更新分类图标和图书封面')
    parser.add_argument('--force', action='store_true', help='强制更新所有图书封面，包括已有封面的图书')
    args = parser.parse_args()

    print('正在更新分类图标...')
    updated_cats = 0
    for cat in BookCategory.objects.all():
        if cat.name in CATEGORY_ICONS:
            cat.icon = CATEGORY_ICONS[cat.name]
            cat.save()
            updated_cats += 1
            print(f'  更新分类图标: {cat.name}')
    print(f'  共更新 {updated_cats} 个分类图标')

    if args.force:
        books = Book.objects.all()
        print(f'\n正在强制更新所有图书封面（--force）...')
    else:
        books = Book.objects.filter(cover_url='') | Book.objects.filter(cover_url__isnull=True)
        count = books.count()
        print(f'\n正在检查图书封面...')
        print(f'  发现 {count} 本图书缺少封面')

    updated_books = 0
    for book in books:
        prompt = BOOK_COVER_PROMPTS.get(
            book.title,
            f'book cover design, {book.title}, elegant and professional'
        )
        book.cover_url = cover_url(prompt)
        book.save(update_fields=['cover_url'])
        updated_books += 1
        print(f'  更新封面: {book.title}')

    print(f'\n✅ 完成！更新了 {updated_cats} 个分类图标，更新了 {updated_books} 本图书封面')


if __name__ == '__main__':
    main()

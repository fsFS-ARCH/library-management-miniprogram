import json
from urllib.parse import quote

with open(r'e:\book_manage_system\backend\apps\books\fixtures\sample_books.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

base_url = 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image'

category_prompts = {
    1: 'literature category icon, open book with quill pen, flowing ink, warm amber and cream, elegant literary symbol',
    2: 'technology category icon, circuit board pattern, digital nodes, electric blue and silver, modern tech symbol',
    3: 'history category icon, ancient scroll with compass, vintage map texture, warm brown and gold, scholarly symbol',
    4: 'business category icon, rising chart with gears, professional green and navy, management symbol',
    5: 'art category icon, painter palette with brush, creative splashes, vibrant rainbow colors, artistic symbol',
    6: 'science category icon, atom with orbiting electrons, starfield background, purple and cyan, scientific symbol',
    7: 'philosophy category icon, Greek column with owl, marble texture, deep blue and gold, wisdom symbol',
    8: 'psychology category icon, brain with connection paths, calm teal waves, mind and wellness symbol',
    9: 'children literature category icon, storybook with stars, rainbow arc, playful warm colors, joyful reading symbol',
}

book_prompts = {
    1: 'vintage book cover design, magical realism, solitary figure under golden butterflies, Macondo village silhouette, warm amber and emerald tones, ornate border, literary masterpiece',
    2: 'elegant Chinese classical book cover, red lacquer gate with jade handles, peony blossoms, gold filigree border, ink wash mountain mist, crimson and gold palette, traditional Chinese art style',
    3: 'modern programming book cover, Python logo in glowing blue code, cascading syntax on dark background, neon circuit traces, tech blue and yellow accent, clean geometric layout',
    4: 'technical textbook cover, layered computer architecture diagram, binary streams, processor blueprint, deep navy and electric blue, precise grid layout, authoritative engineering aesthetic',
    5: 'historical narrative book cover, Ming Dynasty imperial palace, golden dragon motif, red seal stamp, ancient scroll texture, vermilion and gold, dramatic Chinese historical painting',
    6: 'cosmic book cover design, swirling galaxy with clock hands, spacetime curvature visualization, deep indigo and starlight white, Stephen Hawking tribute, elegant scientific illustration',
    7: 'dreamy book cover, small boy on tiny planet with rose, golden wheat field below, watercolor illustration style, soft pastel sky with stars, whimsical French literary classic',
    8: 'AI textbook cover, glowing neural network layers, abstract brain with digital synapses, deep purple and cyan, mathematical notation overlay, cutting-edge technology aesthetic',
    9: 'professional economics textbook cover, supply demand curves in gold, market graph with rising arrow, forest green and cream, classical column motif, authoritative academic design',
    10: 'creative design book cover, everyday objects reimagined, door handle and teapot silhouette, warm orange and teal, minimalist Bauhaus style, cognitive design thinking',
    11: 'poignant literary cover, lone figure walking through vast golden wheat field at sunset, rural China landscape, warm earth tones, ink wash painting style, contemplative mood',
    12: 'vintage Chinese literature cover, walled city silhouette, figure trapped between two doors, sepia and muted blue, 1940s Shanghai atmosphere, classical Chinese modernism',
    13: 'warm Japanese novel cover, cozy storefront glowing at night, mailbox with letters, warm amber light, starry sky above, nostalgic Japanese illustration, magical realism',
    14: 'epic sci-fi book cover, three suns in alien sky, massive spacecraft armada, dark cosmic void, metallic silver and deep red, hard science fiction aesthetic, dramatic space opera',
    15: 'Chinese literary cover, vast loess plateau landscape, two brothers standing on yellow earth, wheat fields stretching to horizon, warm ochre and sky blue, realist painting style',
    16: 'dark mystery novel cover, two silhouettes walking under pale sun, long shadows on empty street, noir atmosphere, black and white with cold blue accent, Japanese thriller aesthetic',
    17: 'emotional novel cover, colorful kite flying over Kabul rooftops, golden sky with falling snow, boy running below, warm amber and sky blue, Middle Eastern landscape painting',
    18: 'literary fiction cover, dense green forest with path, autumn leaves falling, melancholic atmosphere, muted green and brown, Japanese minimalist aesthetic, wistful mood',
    19: 'classic Chinese literature cover, old Beijing hutong street, rickshaw puller silhouette against sunset, warm earth tones, traditional Chinese painting, social realism',
    20: 'professional web dev book cover, JavaScript golden logo, browser rendering engine diagram, modern gradient from yellow to orange, code snippets overlay, cutting-edge tech design',
    21: 'academic textbook cover, binary tree and sorting visualization, mathematical proof notation, forest green and white, structured geometric layout, MIT Press classic style',
    22: 'software engineering book cover, 23 geometric pattern tiles arranged in grid, abstract UML diagrams, navy blue and silver, structured engineering aesthetic, Gang of Four tribute',
    23: 'computer science textbook cover, red-black tree visualization, graph traversal animation, teal and dark blue, algorithm flowchart overlay, academic precision design',
    24: 'ML textbook cover, watermelon slice with data points, decision tree growing from circuit board, fresh green and pink, Chinese AI education classic, playful yet academic',
    25: 'container tech book cover, Docker whale carrying containers, cloud infrastructure diagram, ocean blue and white, microservices architecture, modern DevOps aesthetic',
    26: 'ambitious history book cover, evolution from ape to modern human, cave paintings to skyscrapers, earth tone palette, panoramic timeline, sweeping historical narrative',
    27: 'futuristic book cover, digital human silhouette with data streams, biotech and AI fusion, electric blue and gold, transhumanist vision, speculative future design',
    28: 'Chinese history book cover, Ming Dynasty court scene, imperial throne room, yellow silk scroll, red seal and calligraphy, scholarly historical analysis',
    29: 'biography cover, Chinese scholar poet under moonlight, bamboo and ink painting, rice wine cup, elegant ink wash style, jade green and charcoal, literary portrait',
    30: 'iconic biography cover, minimalist silhouette portrait, Apple logo outline, black turtleneck reference, stark black and white with silver accent, revolutionary design aesthetic',
    31: 'ambitious history book cover, world map with civilization spread, rifles and wheat overlay, ancient and modern juxtaposition, earth tones with metallic accents, sweeping narrative',
    32: 'business leadership book cover, geometric principles diagram, concentric circles and arrows, navy and gold, structured decision framework, authoritative corporate design',
    33: 'startup innovation book cover, bold zero transforming to one, minimalist arrow from nothing to creation, black and white with electric green accent, disruptive thinking aesthetic',
    34: 'psychology book cover, dual brain illustration, lightning bolt and turtle, system one and system two, warm and cool color split, cognitive science design',
    35: 'social psychology book cover, interconnected people network, persuasion arrows and levers, deep red and charcoal, power dynamics visualization, compelling design',
    36: 'business strategy book cover, broken chain with new link, disruption wave pattern, steel blue and orange, corporate innovation paradox, analytical design',
    37: 'accessible design book cover, four design principles illustrated, colorful layout examples, playful typography, warm and inviting, Robin Williams design education',
    38: 'color theory book cover, vibrant color wheel spectrum, paint swatches in gradient, rainbow palette arrangement, vivid and saturated, professional color education',
    39: 'art history book cover, classical Greek sculpture merging into modern art, museum gallery perspective, warm gold and deep burgundy, Gombrich masterpiece tribute',
    40: 'UI design book cover, mobile app interface mockups, clean wireframe elements, modern gradient purple to blue, user experience icons, professional design reference',
    41: 'quantum physics book cover, Schrodinger cat in superposition, wave function collapse, double slit experiment, quantum indigo and electric violet, mind-bending science',
    42: 'evolutionary biology book cover, DNA double helix with survival motifs, gene replication visualization, deep green and biological amber, Richard Dawkins classic',
    43: 'popular science book cover, earth from space with scientific instruments, atom to universe scale, warm and inviting colors, humorous science illustration, Bill Bryson style',
    44: 'cosmology book cover, universe contained in walnut shell, multidimensional space visualization, cosmic purple and starlight, Hawking sequel, elegant physics',
    45: 'philosophy novel cover, young girl looking at Greek ruins under starry sky, philosophical symbols floating, midnight blue and gold, magical philosophical journey',
    46: 'classical philosophy book cover, Plato silhouette with Greek columns, golden ratio overlay, marble texture, deep blue and gold, timeless philosophical masterpiece',
    47: 'Chinese philosophy cover, ink painting of sage on mountain, yin yang symbol, bamboo and pine, jade green and charcoal, scholarly wisdom tradition',
    48: 'philosophy book cover, Parthenon to modern thinker timeline, marble busts and books, burgundy and cream, Bertrand Russell masterpiece, intellectual heritage',
    49: 'existential philosophy cover, abstract clock dissolving into void, shadow figure in temporal dimension, charcoal and midnight blue, Heidegger masterpiece, profound depth',
    50: 'social psychology book cover, faceless crowd in formation, individual versus mass, red and grey dramatic contrast, Le Bon classic, group dynamics visualization',
    51: 'individual psychology cover, person climbing mountain at sunrise, overcoming shadow, warm sunrise orange and blue, Adler psychology, inspirational growth',
    52: 'psychoanalysis book cover, surreal dreamscape with floating objects, half-open eye, night blue and silver, Freud masterpiece, unconscious mind exploration',
    53: 'social psychology textbook cover, diverse people in social interaction, connection lines and nodes, teal and warm grey, academic rigor, Myers classic edition',
    54: 'Adlerian psychology cover, person walking confidently toward light, warm golden glow, minimalist Japanese aesthetic, philosophical dialogue, freedom and courage',
    55: 'children classic cover, spider weaving web with words, piglet in barn doorway, farm meadow, soft watercolor illustration, warm and tender, E.B. White classic',
    56: 'children book cover, cheerful girl at school window, barrow school building, cherry blossoms, warm pastel colors, Japanese illustration style, nostalgic education',
    57: 'fantasy book cover, boy wizard on train platform, Hogwarts castle silhouette, magic wand sparks, deep purple and gold, enchanting magical world, J.K. Rowling classic',
    58: 'fairy tale collection cover, little mermaid on rock, snow queen palace, nightingale in tree, dreamy watercolor style, soft blue and gold, classic Danish stories',
    59: 'fairy tale book cover, enchanted forest with cottage, woodland creatures, Brothers Grimm tribute, deep forest green and amber, dark fairy tale atmosphere, German folklore',
    60: 'Chinese children literature cover, thatched house by reed marsh, boy running through reeds, golden sunset, warm earth tones, Cao Wenxuan masterpiece, rural childhood',
}

def make_url(prompt):
    return f'{base_url}?prompt={quote(prompt, safe="")}&image_size=portrait_4_3'

for item in data:
    if item['model'] == 'books.bookcategory':
        pk = item['pk']
        if pk in category_prompts:
            item['fields']['icon'] = make_url(category_prompts[pk])
    elif item['model'] == 'books.book':
        pk = item['pk']
        if pk in book_prompts:
            item['fields']['cover_url'] = make_url(book_prompts[pk])

with open(r'e:\book_manage_system\backend\apps\books\fixtures\sample_books.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

cat_count = len([i for i in data if i['model'] == 'books.bookcategory'])
book_count = len([i for i in data if i['model'] == 'books.book'])
print(f'Done! Updated {cat_count} categories and {book_count} books')

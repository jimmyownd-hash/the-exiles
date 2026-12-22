#!/usr/bin/env python3
"""The camp's own NPC portraits: art/portraits/*_src.* cropped to the game's 6:7 and scaled to its x2 size (126 x 146),
written as assets/icons_x2/npc<number>.png of the mod. The game looks up an NPC's face as npc<portrait number>; a number
no portrait of the game has is found among a content mod's icons."""
import sys, os
from PIL import Image, ImageEnhance
FACES = {'ironfist': 7171, 'kilburn': 7172, 'quartermaster': 7173, 'messenger': 7174, 'gallant': 7175, 'wife': 7176,
         'huntsman': 7177, 'peasant': 7178, 'aldous': 7179,
         'farmer': 7180, 'healer': 7181, 'drillmaster': 7182, 'smith': 7183, 'osgar': 7184, 'hilda': 7185, 'wat': 7186,
         'edric': 7187}
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for name, num in FACES.items():
    f = [x for x in os.listdir(src) if x.startswith('the_exiles_%s_src' % name)][0]
    im = Image.open(os.path.join(src, f)).convert('RGB')
    w, h = im.size
    if w * 7 > h * 6:           # too wide: keep the middle
        nw = h * 6 // 7; x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
    else:                        # too tall: keep the top (head and shoulders)
        nh = w * 7 // 6; im = im.crop((0, 0, w, nh))
    im = im.resize((126, 146), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im.save(os.path.join(out, 'npc%04d.png' % num))
print('portraits:', len(FACES))
# ---- 0.9.1 the second set, in the game's own manner: art/portraits/new_<name>.jpg, cut by hand (centre x, centre y, width)
# and set in a steel frame like the game's portraits
NEW = {'pike': (7188, 500, 440, 750), 'blackwren': (7189, 745, 335, 560),
       'ironfist': (7171, 470, 500, 820), 'kilburn': (7172, 445, 510, 860), 'messenger': (7174, 435, 500, 850), 'gallant': (7175, 435, 520, 880),
       'wife': (7176, 450, 520, 880), 'huntsman': (7177, 470, 530, 890), 'peasant': (7178, 447, 520, 890),
       'quarter': (7173, 470, 520, 880), 'osgar': (7184, 450, 510, 860), 'edith': (7185, 480, 520, 890), 'godwin': (7186, 520, 480, 800), 'edric': (7187, 468, 500, 860), 'rolf': (7190, 465, 520, 800),
       'alden': (7191, 440, 480, 860), 'tolly': (7192, 530, 490, 780), 'aldous': (7179, 460, 480, 810), 'brannock': (7193, 440, 500, 860), 'tavish': (7194, 460, 520, 890), 'dean': (7180, 470, 500, 880),
       'hale': (7195, 480, 470, 790), 'wat': (7196, 470, 500, 860), 'ansel': (7197, 500, 490, 830), 'perrin': (7198, 480, 480, 810), 'wren': (7199, 495, 470, 790), 'oldsoldier': (7170, 460, 425, 720),
       'hob': (7168, 440, 480, 820), 'hild': (7169, 455, 470, 800)}
from PIL import ImageDraw
for name, (num, cx, cy, w) in NEW.items():
    im = Image.open(os.path.join(src, 'new_%s.jpg' % name)).convert('RGB'); h = w * 146 / 126
    cx = min(max(cx, w / 2), im.width - w / 2); cy = min(max(cy, h / 2), im.height - h / 2)
    im = im.crop((round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2))).resize((126, 146), Image.LANCZOS)
    im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.08); d = ImageDraw.Draw(im)
    for i, c in enumerate(((44, 50, 48), (64, 70, 66), (112, 118, 106), (74, 80, 78), (30, 32, 34))): d.rectangle((i, i, 125 - i, 145 - i), outline=c)
    im.save(os.path.join(out, 'npc%04d.png' % num))

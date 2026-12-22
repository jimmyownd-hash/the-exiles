#!/usr/bin/env python3
"""The loading pictures: art/loading/<name>.jpg (painted for the mod, 4:3) -> art/loading/icons/the_exiles_load_<name>.png,
1920 x 1440, framed, the lowest strip dark with a slot where the game draws its bar (x 519-1416, y 1377-1419)."""
import cv2, numpy as np, os
W, H = 1920, 1440; os.makedirs('art/loading/icons', exist_ok=True)
G, N = np.array([78, 150, 196.]), np.array([70, 34, 20.])   # gold and the mod's blue, BGR
for n in ('camp', 'cave', 'hide', 'stable', 'fold'):
    im = cv2.resize(cv2.imread(f'art/loading/{n}.jpg'), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    im = np.clip(im + .45 * (im - cv2.GaussianBlur(im, (0, 0), 1.6)), 0, 255)
    y = np.arange(H, dtype=np.float32)[:, None, None]; k = np.clip((y - 1250) / 100, 0, 1) ** 1.3; im = im * (1 - k) + np.array([10, 9, 12.]) * k
    for a, b, c in ((0, 8, N * .5), (8, 12, G), (12, 22, N), (22, 24, G * .8)):
        for s in (np.s_[a:b, a:W - a], np.s_[H - b:H - a, a:W - a], np.s_[a:H - a, a:b], np.s_[a:H - a, W - b:W - a]): im[s] = c
    im[1373:1423, 515:1420] = G * .8; im[1375:1421, 517:1418] = (6, 5, 8)
    cv2.imwrite(f'art/loading/icons/the_exiles_load_{n}.png', np.clip(im, 0, 255).astype(np.uint8))

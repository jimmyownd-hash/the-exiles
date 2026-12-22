#!/usr/bin/env python3
"""The end of chapter one: the certificate's parchment (art/ending/endings/first_year.png) and the film before it
(videos/first_year.ogv): five of our own screenshots, from cold grey to colour, over the camp's music."""
import subprocess, numpy as np, cv2
from PIL import Image
A = 'art/ending/'; W, H = 1536, 1024
def load(n): return cv2.imread(A + 'src/' + n + '.png')
# ---- the parchment
y, x = np.mgrid[0:H, 0:W].astype(np.float32); edge = np.minimum(np.minimum(x, W - 1 - x), np.minimum(y, H - 1 - y))
rng = np.random.default_rng(6); g = np.zeros((H, W), np.float32)
for c, s in ((20, .05), (160, .03), (700, .02)): g += (cv2.resize(rng.random((c * 2 // 3, c), np.float32), (W, H), interpolation=cv2.INTER_CUBIC) - .5) * s
age = np.clip(1 - (edge - 30) / 210, 0, 1)[..., None] ** 2
px = np.array([.93, .87, .73]) * (1 - age) + np.array([.68, .52, .33]) * age + g[..., None]
src = load('14-campn'); h, w = src.shape[:2]; cut = src[int(h * .36):int(h * .98)]; foot = 372
gray = cv2.cvtColor(cv2.resize(cut, (W, int(W * cut.shape[0] / w))), cv2.COLOR_BGR2GRAY)[:foot].astype(np.float32) / 255
soft = cv2.GaussianBlur(gray, (0, 0), 9); line = np.clip((soft - gray) * 5, 0, 1); tone = np.clip(1 - (gray - .08) / .55, 0, 1) ** 1.5
top = H - foot - 14; fade = np.clip((y[top:top + foot] - 700) / 90, 0, 1) * np.clip((edge[top:top + foot] - 30) / 130, 0, 1)
k = (np.clip(tone * .62 + line * .7, 0, 1) * fade)[..., None]; px[top:top + foot] = px[top:top + foot] * (1 - k) + np.array([.25, .14, .08]) * k
r = np.hypot(x - 768, y - 133); gl = np.clip(1 - (r - 74) / 55, 0, 1)[..., None] * .4; px = px * (1 - gl) + np.array([.12, .16, .34]) * gl
px[r < 81] = (.70, .55, .28); px[r < 74] = (.06, .07, .14)
for i, c in ((36, (.70, .55, .28)), (31, (.10, .15, .34)), (10, (.70, .55, .28)), (5, (.06, .07, .14))): px[edge < i] = c
Image.fromarray((np.clip(px, 0, 1) * 255 + .5).astype(np.uint8)).save(A + 'endings/first_year.png')
# ---- the film: 960 x 540, 24 frames a second
FW, FH, R, S, X = 960, 540, 24, 4.6, 1.0; names = ['08-gate', '14-campn', '10-square', '02-ha', '09-campfar']; pics = [load(n) for n in names]
move = [(1, 1.16, .62, .45), (1, 1.2, .5, .62), (1.16, 1, .5, .5), (1, 1.18, .4, .55), (1.2, 1, .6, .45)]
vig = np.clip(1.12 - .55 * np.hypot((np.arange(FW) / FW - .5)[None] * 1.5, (np.arange(FH) / FH - .5)[:, None] * 1.5) ** 2, 0, 1).astype(np.float32); vig = cv2.merge([vig] * 3)
def frame(i, u):
    a, b, cx, cy = move[i]; z = a + (b - a) * u * u * (3 - 2 * u); im = pics[i]; h, w = im.shape[:2]; s = min(w / FW, h / FH) / z; cw, ch = FW * s, FH * s
    M = np.float32([[1 / s, 0, -(w - cw) * cx / s], [0, 1 / s, -(h - ch) * cy / s]]); return cv2.warpAffine(im, M, (FW, FH), flags=cv2.INTER_AREA if s > 1 else cv2.INTER_LINEAR)
step = S - X; total = step * len(pics) + X; n = int(total * R)
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{FW}x{FH}', '-r', str(R), '-i', '-', '-i', 'music_src/the_exiles_knights.mp3', '-t', f'{total:.2f}',
    '-af', f'afade=in:d=1,afade=out:st={total - 3:.2f}:d=3', '-c:v', 'libtheora', '-q:v', '7', '-pix_fmt', 'yuv420p', '-c:a', 'libvorbis', '-ar', '44100', '-ac', '2', '-q:a', '3', '-map_metadata', '-1', A + 'videos/first_year.ogv'], stdin=subprocess.PIPE)
for f in range(n):
    t = f / R; i = min(int(t / step), len(pics) - 1); u = (t - i * step) / S; im = frame(i, min(u, 1))
    if i and t - i * step < X: q = (t - i * step) / X; im = cv2.addWeighted(frame(i - 1, (t - (i - 1) * step) / S), 1 - q, im, q, 0)
    warm = min(1, max(0, (t - 2) / (total * .55))); gy = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); cold = cv2.multiply(gy, np.array([.80, .95, 1.02, 0]))
    im = cv2.addWeighted(cold, 1 - warm, cv2.multiply(im, np.array([.90, 1.03, 1.12, 0])), warm, 0)
    a = min(1, t / 1.2, (total - t) / 1.5); p.stdin.write(np.clip(im * vig * max(a, 0), 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); assert p.wait() == 0; print('ending %.1f s' % total)

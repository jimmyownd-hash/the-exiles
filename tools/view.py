import json, sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
exp, plan, out = sys.argv[1], sys.argv[2], sys.argv[3]
views = [(38, -90), (30, -60), (32, -125)] if len(sys.argv) < 5 else [tuple(map(float, v.split(','))) for v in sys.argv[4:]]
d = json.load(open(exp))['map']['terrain']
H = np.array(d['height_map'], dtype=float).reshape(128, 128) * d['height_scale']
img = np.asarray(Image.open(plan).convert('RGB').resize((128, 128), Image.BILINEAR), dtype=float) / 255
x = np.arange(128); y = np.arange(128); X, Y = np.meshgrid(x, y)
# hillshade
gy, gx = np.gradient(H, 512)
az, alt = np.radians(315), np.radians(45)
slope = np.pi / 2 - np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
sh = np.sin(alt) * np.sin(slope) + np.cos(alt) * np.cos(slope) * np.cos(az - aspect)
sh = np.clip(0.45 + 0.75 * sh, 0, 1.25)[..., None]
col = np.clip(img * sh, 0, 1)
fig = plt.figure(figsize=(9 * len(views), 7), dpi=110)
for i, (el, azim) in enumerate(views):
    ax = fig.add_subplot(1, len(views), i + 1, projection='3d')
    ax.plot_surface(X, Y, H / 512, facecolors=col, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False)
    ax.set_box_aspect((1, 1, 0.3), zoom=1.45); ax.view_init(el, azim); ax.set_axis_off(); ax.invert_yaxis()
    ax.set_xlim(16, 112); ax.set_ylim(112, 16)
plt.subplots_adjust(0, 0, 1, 1, 0, 0); fig.savefig(out, facecolor='#20242a'); print('wrote', out)

#!/usr/bin/env python3
"""The clerk's silver spoon (item 14139): art/items/the_exiles_spoon.png, drawn at the size of the game's item pictures."""
import cairocffi as c, math
W, H = 64, 124
S = c.ImageSurface(c.FORMAT_ARGB32, W * 4, H * 4); x = c.Context(S); x.scale(4, 4)
x.translate(W / 2, H / 2); x.rotate(.32); x.translate(-W / 2, -H / 2)
def grad(x0, y0, x1, y1, st):
    g = c.LinearGradient(x0, y0, x1, y1)
    for o, r, gr, b in st: g.add_color_stop_rgb(o, r, gr, b)
    return g
silver = [(0, .30, .32, .37), (.25, .72, .75, .80), (.45, .97, .98, 1), (.62, .66, .69, .76), (1, .24, .25, .31)]
def shape():
    x.move_to(30.2, 46); x.curve_to(30.6, 66, 30.2, 84, 28.6, 100); x.curve_to(28, 108, 30, 113, 32, 113); x.curve_to(34, 113, 36, 108, 35.4, 100); x.curve_to(33.8, 84, 33.4, 66, 33.8, 46); x.close_path()
def bowl(k=0):
    x.new_sub_path(); x.move_to(32, 8 + k); x.curve_to(44 - k, 8 + k, 46.5 - k, 27, 42 - k, 38 - k); x.curve_to(39, 46 - k, 35, 48 - k, 32, 49 - k); x.curve_to(29, 48 - k, 25, 46 - k, 22 + k, 38 - k); x.curve_to(17.5 + k, 27, 20 + k, 8 + k, 32, 8 + k); x.close_path()
for f in (shape, bowl):
    f(); x.set_source(grad(28.4, 0, 35.6, 0, silver) if f is shape else grad(18, 0, 46, 10, silver)); x.fill_preserve(); x.set_source_rgba(.08, .08, .12, .9); x.set_line_width(1.1); x.stroke()
bowl(3.4); g = c.RadialGradient(36, 34, 2, 32, 26, 22)
for o, a, b, d in ((0, .95, .97, 1), (.35, .62, .66, .73), (.8, .36, .38, .45), (1, .22, .23, .29)): g.add_color_stop_rgb(o, a, b, d)
x.set_source(g); x.fill()
x.set_source_rgba(1, 1, 1, .85); x.set_line_width(1.4); x.set_line_cap(c.LINE_CAP_ROUND); x.arc(32, 27, 12, 3.5, 4.5); x.stroke()
x.set_source_rgba(.12, .12, .18, .8); x.set_line_width(.8)   # an A for Ansel on the handle
x.move_to(30.4, 107); x.line_to(32, 102.4); x.line_to(33.6, 107); x.move_to(31, 105.4); x.line_to(33, 105.4); x.stroke()
from PIL import Image
im = Image.frombuffer('RGBa', (W * 4, H * 4), bytes(S.get_data()), 'raw', 'BGRa', 0, 1).convert('RGBA').resize((W, H), Image.LANCZOS)
im.save('art/items/the_exiles_spoon.png')
im.resize((W * 4, H * 4)).save('/tmp/spoon.png')

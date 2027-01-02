"""The new Barbarian: green sheets keyed, feet lined up, packed for the game.
python3 art-source/world/pack_barb_new.py
Writes app/src/main/assets/hero_bar_new.js and preview cuts in /tmp/barbprev.
"""
import os, io, json, base64
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'barb_new')
OUT = os.path.join(HERE, '..', '..', 'app', 'src', 'main', 'assets', 'hero_bar_new.js')
PREV = '/tmp/barbprev'
BODY = 168  # head to boot, in the packed picture

def key_green(im):
    a = np.asarray(im.convert('RGB'), np.float32)
    border = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    bg = np.median(border, 0)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # how much greener than the other channels, against the floor
    excess = g - np.maximum(r, b)
    floor = float(bg[1] - max(bg[0], bg[2]))
    k = excess / max(floor, 1)
    al = 1 - np.clip((k - 0.08) / 0.55, 0, 1)
    # keep dark leather and hair even if a little green spilled on them
    dark = (r + g + b) < 90
    al = np.where(dark & (k < 0.72), np.maximum(al, 0.92), al)
    # despill: pull green down on the fringe and anywhere the floor shows through
    spill = np.clip((excess - 4) / 40, 0, 1) * (1 - al * 0.35)
    g2 = g - spill * np.maximum(0, g - np.maximum(r, b) - 2)
    col = np.stack([r, g2, b], -1)
    # un-premultiply the green that remains in soft edges
    edge = (al > 0.02) & (al < 0.98)
    if edge.any():
        col[edge] = np.clip((col[edge] - (1 - al[edge, None]) * bg) / np.maximum(al[edge, None], 0.2), 0, 255)
        col[edge, 1] = np.minimum(col[edge, 1], np.maximum(col[edge, 0], col[edge, 2]) + 8)
    al = np.clip(al, 0, 1)
    al[al < 0.04] = 0
    rgba = np.dstack([col, al * 255]).astype(np.uint8)
    return rgba

def spans(mask, n):
    col = mask.any(0)
    runs, on = [], False
    for i, v in enumerate(col):
        if v and not on:
            s = i; on = True
        elif not v and on:
            runs.append((s, i)); on = False
    if on:
        runs.append((s, len(col)))
    # merge tiny gaps inside one figure
    merged = []
    for a, b in runs:
        if merged and a - merged[-1][1] < 12:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    merged = [r for r in merged if r[1] - r[0] > 20]
    if len(merged) != n:
        # fall back to equal columns if the gap split missed
        w = mask.shape[1]
        merged = [(int(i * w / n), int((i + 1) * w / n)) for i in range(n)]
    return merged

def cut_figure(rgba, x0, x1):
    sl = rgba[:, max(0, x0 - 4):min(rgba.shape[1], x1 + 4)]
    al = sl[..., 3] > 24
    ys, xs = np.where(al)
    if len(ys) == 0:
        raise SystemExit('empty figure')
    y0, y1 = ys.min(), ys.max() + 1
    xA, xB = xs.min(), xs.max() + 1
    fig = sl[y0:y1, xA:xB].copy()
    return fig

def foot_and_center(fig):
    al = fig[..., 3] > 40
    h, w = al.shape
    # boots are wide; an axe tip is a thin low spike
    widths = al.sum(1)
    foot = h - 1
    for y in range(h - 1, -1, -1):
        if widths[y] >= max(8, w * 0.08):
            foot = y
            break
    band = al[max(0, foot - int(h * 0.28)):foot + 1]
    xs = np.where(band)[1]
    cx = float(np.median(xs)) if len(xs) else w / 2
    # head: first row with a solid width, ignoring a raised axe if it sticks up thin
    top = 0
    for y in range(h):
        if widths[y] >= max(10, w * 0.12):
            top = y
            break
    return foot, cx, top

def place(fig, foot, cx, top, scale):
    im = Image.fromarray(fig, 'RGBA')
    nw, nh = max(1, round(im.width * scale)), max(1, round(im.height * scale))
    im = im.resize((nw, nh), Image.LANCZOS)
    foot, cx, top = foot * scale, cx * scale, top * scale
    # canvas big enough for the axe, feet on a shared line, body centered
    pad_x, pad_top, pad_bot = 8, 6, 10
    W = int(np.ceil(nw + pad_x * 2))
    H = int(np.ceil(nh + pad_top + pad_bot))
    canvas = Image.new('RGBA', (W, H))
    ox = int(round(W / 2 - cx))
    oy = int(round(pad_top - top))
    # keep the whole figure on the canvas
    ox = max(0, min(ox, W - nw))
    oy = max(0, min(oy, H - nh))
    canvas.paste(im, (ox, oy), im)
    ax = ox + cx
    ay = oy + foot
    return canvas, ax, ay, (ay - oy - top) 

def tone(fig, ref):
    a = np.asarray(fig).astype(np.float32)
    m = a[..., 3] > 80
    if m.sum() < 30 or ref is None:
        return fig
    mean = a[..., :3][m].mean(0)
    gain = np.clip(ref / np.maximum(mean, 1), 0.92, 1.08)
    a[..., :3] = np.clip(a[..., :3] * gain, 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA')

def load_row(name, n):
    rgba = key_green(Image.open(os.path.join(SRC, name)))
    mask = rgba[..., 3] > 24
    figs = []
    for x0, x1 in spans(mask, n):
        figs.append(cut_figure(rgba, x0, x1))
    return figs

def main():
    os.makedirs(PREV, exist_ok=True)
    idle = load_row('idle_5dir_S_SE_E_NE_N.jpg', 5)  # S SE E NE N
    walks = {
        'S': load_row('walk_S.jpg', 4),
        'SE': load_row('walk_SE.jpg', 4),
        'E': load_row('walk_E.jpg', 4),
        'NW': load_row('walk_NW.jpg', 4),
    }
    print('body height', BODY)

    packed = {}  # name -> (image, ax, ay)
    refs = {}
    names_idle = ['S', 'SE', 'E', 'NE', 'N']
    for name, fig in zip(names_idle, idle):
        f, c, t = foot_and_center(fig)
        canvas, ax, ay, body = place(fig, f, c, t, BODY / max(1, f - t))
        packed['idle_' + name] = (canvas, ax, ay)
        a = np.asarray(canvas).astype(np.float32)
        m = a[..., 3] > 80
        refs[name] = a[..., :3][m].mean(0)
        canvas.save(os.path.join(PREV, 'idle_%s.png' % name))
        print('idle', name, canvas.size, 'foot', round(ay, 1), 'body', round(body, 1))

    for d, figs in walks.items():
        for i, fig in enumerate(figs):
            f, c, t = foot_and_center(fig)
            canvas, ax, ay, body = place(fig, f, c, t, BODY / max(1, f - t))
            canvas = tone(canvas, refs.get(d, refs['S']))
            packed['walk_%s_%d' % (d, i)] = (canvas, ax, ay)
            canvas.save(os.path.join(PREV, 'walk_%s_%d.png' % (d, i)))
            print('walk', d, i, canvas.size, 'foot', round(ay, 1), 'body', round(body, 1))

    # atlas
    items = list(packed.items())
    x = y = row_h = 0
    W = 1024
    pos = {}
    for name, (im, ax, ay) in items:
        if x + im.width + 2 > W:
            x = 0
            y += row_h + 2
            row_h = 0
        pos[name] = (x, y, im.width, im.height, round(ax, 1), round(ay, 1))
        x += im.width + 2
        row_h = max(row_h, im.height)
    H = y + row_h
    atlas = Image.new('RGBA', (W, H))
    for name, (im, ax, ay) in items:
        px, py = pos[name][:2]
        atlas.paste(im, (px, py), im)
    atlas.save(os.path.join(PREV, 'atlas.png'))
    buf = io.BytesIO()
    atlas.save(buf, 'WEBP', quality=84, alpha_quality=86, method=6)
    raw = buf.getvalue()
    print('atlas', atlas.size, 'webp', len(raw))
    payload = {
        'img': 'data:image/webp;base64,' + base64.b64encode(raw).decode(),
        'body': BODY,
        'fr': pos,
    }
    open(OUT, 'w').write('window.BARNEWART=' + json.dumps(payload, separators=(',', ':')) + ';\n')
    print('wrote', OUT, os.path.getsize(OUT))

if __name__ == '__main__':
    main()

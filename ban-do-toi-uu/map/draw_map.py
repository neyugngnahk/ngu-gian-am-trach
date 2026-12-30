#!/usr/bin/env python3
"""Sinh mặt bằng từng tầng và lộ trình từng chương từ map.json. Chạy: python draw_map.py"""
import contextlib, math, os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
with open(os.devnull, 'w', encoding='utf-8') as null, contextlib.redirect_stdout(null):
    import check_map as C
M, R, L, P = C.M, C.R, C.L, C.P
NUM = {r['id']: i + 1 for i, r in enumerate(sorted(M['rooms'], key=lambda r: (r['level'], r['z'], r['x'])))}
LEVEL = {0: 'Mặt đất', 1: 'Gác và mái (+3,5 m)', -1: 'Tầng ngầm (-2,5 m)'}
FILL = {'room': (238, 226, 204), 'yard': (214, 228, 196), 'corridor': (222, 218, 210), 'loft': (228, 210, 186)}
INK = (45, 34, 28)
def font(n): return ImageFont.truetype('C:/Windows/Fonts/arial.ttf', n)
def bold(n):
    p = 'C:/Windows/Fonts/arialbd.ttf'
    return ImageFont.truetype(p if os.path.exists(p) else 'C:/Windows/Fonts/arial.ttf', n)

def wrap(d, text, f, width):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else:
            if not cur: return None
            lines.append(cur); cur = word
            if d.textlength(cur, font=f) > width: return None
    return lines + [cur]

def label(img, d, r, x0, y0, x1, y1, size, avoid=()):
    """tên phòng vừa trong ô; ô hẹp thì xoay dọc hoặc chỉ ghi số"""
    n = NUM[r['id']]
    text = f"{n}. {r['name']}"
    w, h = x1 - x0, y1 - y0
    for s in range(size, 10, -1):
        f = font(s)
        if h > w * 2.5:
            if d.textlength(text, font=f) <= h - 50 and s + 4 <= w - 8:
                t = Image.new('RGBA', (int(d.textlength(text, font=f)) + 4, s + 6), (0, 0, 0, 0))
                ImageDraw.Draw(t).text((2, 0), text, font=f, fill=INK)
                t = t.rotate(90, expand=True)
                px = x0 + (w - t.width) / 2
                def hit(yy):
                    return sum(max(0, min(px + t.width, c) - max(px, a)) * max(0, min(yy + t.height, e) - max(yy, b)) for a, b, c, e in avoid)
                mid = y0 + h * 0.38 - t.height / 2
                py = min([mid] + [y0 + 8 + (h - t.height - 16) * i / 20 for i in range(21)], key=lambda v: (hit(v), abs(v - mid)))
                img.paste(t, (int(px), int(py)), t)
                return True
            continue
        lines = wrap(d, text, f, w - 12)
        if lines and len(lines) * (s + 3) <= h - 8:
            th = len(lines) * (s + 3)
            tw = max(d.textlength(t, font=f) for t in lines)
            mid = y0 + (h - th) / 2
            bx0, bx1 = x0 + (w - tw) / 2, x0 + (w + tw) / 2
            # chọn chỗ đặt tên đè ít vật cản nhất: giữa, trên, dưới, rồi các nấc ở giữa
            def hit(xx, yy):
                return sum(max(0, min(xx + tw, c) - max(xx, a)) * max(0, min(yy + th, e) - max(yy, b)) for a, b, c, e in avoid)
            xs = [bx0] + [x0 + 6 + (w - tw - 12) * i / 8 for i in range(9)]
            m = max(4, min(34, (h - th) / 3))
            ys = [mid] + [y0 + m + (h - th - 2 * m) * i / 8 for i in range(9)]
            bx, y = min(((xx, yy) for xx in xs for yy in ys), key=lambda v: (hit(*v), abs(v[1] - mid) + abs(v[0] - bx0)))
            for line in lines:
                d.text((bx + (tw - d.textlength(line, font=f)) / 2, y), line, font=f, fill=INK); y += s + 3
            return True
    d.text(((x0 + x1) / 2, (y0 + y1) / 2), str(n), font=bold(14), fill=INK, anchor='mm')
    return False

class Panel:
    def __init__(self, level, scale, ox, oy):
        self.level, self.k, self.ox, self.oy = level, scale, ox, oy
    def pt(self, x, z): return (self.ox + x * self.k, self.oy + z * self.k)
    def rect(self, r): return (*self.pt(r['x'], r['z']), *self.pt(r['x'] + r['width'], r['z'] + r['depth']))

def rooms(img, d, p, size, highlight=None):
    for r in M['rooms']:
        if r['level'] != p.level: continue
        box = p.rect(r)
        fill = FILL[r['kind']]
        if highlight is not None and r['id'] not in highlight: fill = (236, 236, 236)
        d.rectangle(box, fill=fill, outline=INK, width=3 if r['kind'] != 'yard' else 2)
        for o in r.get('blockers', []):
            d.rectangle((*p.pt(r['x'] + o['x'], r['z'] + o['z']), *p.pt(r['x'] + o['x'] + o['w'], r['z'] + o['z'] + o['d'])), fill=(150, 138, 122), outline=INK)
        avoid = [(*p.pt(r['x'] + o['x'] - 0.2, r['z'] + o['z'] - 0.2), *p.pt(r['x'] + o['x'] + o['w'] + 0.2, r['z'] + o['z'] + o['d'] + 0.2))
                 for o in r.get('blockers', [])]
        if p.k >= 30:                        # mặt bằng tầng: tên vật cản và mốc nhìn
            named = set()
            for o in sorted(r.get('blockers', []), key=lambda o: -max(o['w'], o['d'])):
                if o['label'] in named: continue
                f = font(15)
                t = Image.new('RGBA', (int(d.textlength(o['label'], font=f)) + 6, 19), (255, 253, 245, 225))
                ImageDraw.Draw(t).text((3, 1), o['label'], font=f, fill=INK)
                if o['d'] > o['w']: t = t.rotate(90, expand=True)
                cx, cy = p.pt(r['x'] + o['x'] + o['w'] / 2, r['z'] + o['z'] + o['d'] / 2)
                img.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)
                named.add(o['label'])
            mx, my = p.pt(r['x'] + r['landmark_at'][0], r['z'] + r['landmark_at'][1])
            star = [(mx + (11 if i % 2 == 0 else 4.5) * math.sin(i * math.pi / 5), my - (11 if i % 2 == 0 else 4.5) * math.cos(i * math.pi / 5)) for i in range(10)]
            d.polygon(star, fill=(215, 150, 0), outline=INK)
        if p.k >= 30:
            sx, sy = p.pt(r['x'] + r['landmark_at'][0], r['z'] + r['landmark_at'][1])
            avoid.append((sx - 13, sy - 13, sx + 13, sy + 13))
        label(img, d, r, *box, size, avoid)

def door(d, p, l, src):
    """src: phòng nằm trên tầng đang vẽ"""
    x, y = p.pt(*P[l['id']])
    a, b = R[l['from']], R[l['to']]
    t = l['type']
    if t in C.VERTICAL:
        other = l['to'] if src == l['from'] else l['from']
        same = [k for k in L if k['type'] in C.VERTICAL and src in (k['from'], k['to']) and k['id'] < l['id']]
        r = R[src]
        # giữ ký hiệu trong phòng của tầng này, không đè lên tên
        bx0, by0, bx1, by1 = p.rect(r)
        x = min(max(x, bx0 + 24), bx1 - 24); y = min(max(y, by0 + 16), by1 - 16)
        if r['kind'] != 'corridor' or r['depth'] > r['width']:
            y = by1 - 16 - 30 * len(same)
            x = min(max(x, bx0 + 24), bx1 - 24)
        up = R[other]['level'] > p.level
        oneway = l.get('oneway')
        col = (170, 30, 30) if l.get('requires') else (90, 40, 140) if oneway else (20, 90, 90)
        arrow = '▲' if up else '▼'
        if oneway and src == l['to']: col, arrow = (130, 130, 130), '×'
        txt = f"{arrow}{NUM[other]}"
        d.rounded_rectangle((x - 22, y - 12, x + 22, y + 12), 5, fill='white', outline=col, width=3 if not oneway else 2)
        d.text((x, y), txt, font=bold(15), fill=col, anchor='mm')
        return
    vertical = abs(a['x'] + a['width'] - b['x']) < 1e-6 or abs(b['x'] + b['width'] - a['x']) < 1e-6
    half = 0.65 * p.k
    seg = (x, y - half, x, y + half) if vertical else (x - half, y, x + half, y)
    col = {'door': (150, 95, 40), 'gate': (30, 130, 60), 'arch': (255, 255, 255), 'beam': (120, 80, 50),
           'bolt': (30, 90, 200), 'lock': (200, 30, 30)}[t]
    if l.get('requires') and t != 'lock': col = (200, 30, 30) if t != 'gate' else (210, 120, 0)
    d.line(seg, fill=col, width=9)
    if t == 'arch': d.line(seg, fill=(160, 160, 160), width=2)
    if l.get('sealed_by'):
        d.ellipse((x - 11, y - 11, x + 11, y + 11), outline=(235, 120, 0) if l['sealed_by'] == 'ring5' else (120, 40, 170), width=3)
    if t == 'lock':
        d.rectangle((x - 6, y - 4, x + 6, y + 7), fill=(200, 30, 30), outline=INK)
        d.arc((x - 4, y - 11, x + 4, y + 1), 180, 360, fill=INK, width=2)
    if t == 'bolt':
        target = R[l['bolt_from']]
        cx, cy = p.pt(target['x'] + target['width'] / 2, target['z'] + target['depth'] / 2)
        if vertical: s = 1 if cx > x else -1; tri = [(x + 14 * s, y), (x + 4 * s, y - 7), (x + 4 * s, y + 7)]
        else: s = 1 if cy > y else -1; tri = [(x, y + 14 * s), (x - 7, y + 4 * s), (x + 7, y + 4 * s)]
        d.polygon(tri, fill=col)
    ring = [q for q in l.get('requires', []) if q.startswith('ring')]
    if ring:
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill='white', outline=(210, 120, 0), width=2)
        d.text((x, y), ring[0][-1], font=bold(13), fill=INK, anchor='mm')

def links(d, p):
    for l in L:
        for src in (l['from'], l['to']):
            if R[src]['level'] == p.level:
                door(d, p, l, src)
                if l['type'] not in C.VERTICAL: break

def legend(d, x, y, width):
    d.text((x, y), 'Chú giải', font=bold(24), fill=INK); y += 40
    rows = [((150, 95, 40), 'Cửa thường'), ((255, 255, 255), 'Lối mở / vòm'), ((30, 130, 60), 'Cổng ngõ'),
            ((210, 120, 0), 'Cổng ngõ mở theo vòng nến'), ((30, 90, 200), 'Then một phía (mũi tên chỉ bên có then), mở xong là đường tắt'),
            ((200, 30, 30), 'Khóa (cần chìa, câu đố hoặc vòng nến)'), ((120, 80, 50), 'Xà gỗ trên mái')]
    for col, text in rows:
        d.line((x, y + 10, x + 40, y + 10), fill=col, width=9)
        if col == (255, 255, 255): d.rectangle((x, y + 5, x + 40, y + 15), outline=(160, 160, 160))
        for line in wrap(d, text, font(18), width - 55): d.text((x + 52, y), line, font=font(18), fill=INK); y += 23
        y += 6
    for text in ['Số 1-4 trong vòng tròn: mở khi thắp vòng nến đó',
                 'Vành cam: cửa đóng sập sau vòng 5, mở lại khi rải thuốc',
                 'Vành tím: lối bị sập hoặc bị chặn giữa truyện',
                 'Sao vàng: mốc nhìn của phòng (tên mốc ở danh sách)',
                 '▲n / ▼n: thang, cửa sập lên/xuống phòng số n (đỏ: có khóa; tím: một chiều; ×n: đầu đến của lối rơi)']:
        for line in wrap(d, text, font(18), width): d.text((x, y), line, font=font(18), fill=INK); y += 23
        y += 8
    return y + 10

def floor(level, name):
    rs = [r for r in M['rooms'] if r['level'] == level]
    k = 34
    minx, minz = min(r['x'] for r in rs), min(r['z'] for r in rs)
    maxx, maxz = max(r['x'] + r['width'] for r in rs), max(r['z'] + r['depth'] for r in rs)
    plan_w, plan_h = int((maxx - minx) * k), int((maxz - minz) * k)
    side = 520
    height = max(plan_h + 160, 620 + 44 * len(rs))
    img = Image.new('RGB', (plan_w + side + 80, height), (250, 248, 243))
    d = ImageDraw.Draw(img)
    d.text((40, 20), f'Ngũ Gian Âm Trạch - {LEVEL[level]}', font=bold(32), fill=INK)
    d.text((40, 62), 'Bắc ở trên. Lưới 1 ô = 5 m. Khối nâu sẫm là vật cản phải đi vòng.', font=font(18), fill=INK)
    p = Panel(level, k, 40 - minx * k, 110 - minz * k)
    for gx in range(math.ceil(minx / 5) * 5, int(maxx) + 1, 5):
        d.line((*p.pt(gx, minz), *p.pt(gx, maxz)), fill=(225, 222, 215))
    for gz in range(math.ceil(minz / 5) * 5, int(maxz) + 1, 5):
        d.line((*p.pt(minx, gz), *p.pt(maxx, gz)), fill=(225, 222, 215))
    rooms(img, d, p, 23)
    links(d, p)
    sx = plan_w + 80
    height_extra = 0
    y = legend(d, sx, 110, side - 30)
    d.text((sx, y), 'Danh sách (số, tên, rộng x sâu)', font=bold(20), fill=INK); y += 32
    for r in sorted(rs, key=lambda r: NUM[r['id']]):
        d.text((sx, y), f"{NUM[r['id']]}. {r['name']}  ({r['width']} x {r['depth']} m)", font=font(17), fill=INK); y += 22
        d.text((sx + 26, y), f"mốc: {r['landmark']}", font=font(14), fill=(110, 90, 70)); y += 22
    img = img.crop((0, 0, img.width, max(int(y) + 30, plan_h + 160)))
    img.save(os.path.join(HERE, name))

def chapter(ch):
    k = 17
    names = ['Mở đầu - Sân Giếng', 'Chương 1 - Bếp, Mận', 'Chương 2 - Gác phơi, Buồng Thêu, hầm', 'Chương 3 - Gian Thuốc, Cẩn',
             'Chương 4 - Buồng Giam và gác mái', 'Chương 5 - Gian Thờ, Huyết Huyệt, Nghịch Trận']
    route = C.route_all[ch]
    used = {r.lstrip('~') for r in route}
    panels = [Panel(0, k, 30, 110), Panel(1, k, 30 + 62 * k, 110), Panel(-1, k, 30 + 62 * k, 110 + 45 * k)]
    W, H = 30 + 120 * k, 110 + 101 * k
    steps = [s for s in M['steps'] if s['chapter'] == ch]
    img = Image.new('RGB', (W + 640, max(H, 120 + 62 * len(steps))), (250, 248, 243))
    d = ImageDraw.Draw(img)
    d.text((30, 18), f'{names[ch]}', font=bold(32), fill=INK)
    d.text((30, 62), f'Quãng ngắn nhất {C.dist_all[ch]:.0f} m. Đường đỏ: đi bộ; ô tím cùng chữ cái: thang / cửa sập nối hai tầng. Số tròn: thứ tự mục tiêu (bảng bên phải).', font=font(18), fill=INK)
    d.text((30 + 62 * k, 95), LEVEL[1], font=bold(20), fill=INK)
    d.text((30 + 62 * k, 95 + 45 * k), LEVEL[-1], font=bold(20), fill=INK)
    d.text((30, 95), LEVEL[0], font=bold(20), fill=INK)
    for p in panels:
        rooms(img, d, p, 13, highlight=used)
    pan = {p.level: p for p in panels}
    def centre(i): return pan[R[i]['level']].pt(*C.centre(i))
    def at(i, xz): return pan[R[i]['level']].pt(*xz)
    def arrow(a, b, col):
        d.line((*a, *b), fill=col, width=3)
        L_ = math.dist(a, b)
        if L_ > 45:
            ux, uy = (b[0] - a[0]) / L_, (b[1] - a[1]) / L_
            mx, my = a[0] + ux * L_ * .6, a[1] + uy * L_ * .6
            d.polygon([(mx + ux * 8, my + uy * 8), (mx - ux * 5 - uy * 7, my - uy * 5 + ux * 7),
                       (mx - ux * 5 + uy * 7, my - uy * 5 - ux * 7)], fill=col)
    # polyline qua các cửa
    cur_room, cur = route[0], centre(route[0])
    jumps = []
    for a, b in zip(route, route[1:]):
        if b.startswith('~'):          # tỉnh lại: nhảy thẳng, không vẽ đường
            cur = centre(b[1:]); continue
        a = a.lstrip('~')
        if a == b: continue
        link = next(l for l in L if {l['from'], l['to']} == {a, b})
        q = at(a, P[link['id']])
        arrow(cur, q, (200, 30, 40))
        if R[a]['level'] != R[b]['level']:
            q2 = at(b, P[link['id']])
            jumps.append((q, q2))
            q = q2
        cur = q
    arrow(cur, centre(route[-1]), (200, 30, 40))
    letters = {}
    badges = {}
    for q, q2 in jumps:
        key = frozenset((q, q2))
        ch_ = letters.setdefault(key, chr(65 + len(letters)))
        for pt_ in (q, q2):
            if ch_ not in badges.setdefault(pt_, []): badges[pt_].append(ch_)
    for (bx, by), names_ in badges.items():
        by -= 34
        text = ''.join(names_)
        half = 6 + 5 * len(text)
        d.rounded_rectangle((bx - half, by - 11, bx + half, by + 11), 10, fill=(120, 40, 170), outline='white', width=2)
        d.text((bx, by), text, font=bold(14), fill='white', anchor='mm')
    marks = {}
    for i, s in enumerate(steps, 1): marks.setdefault(s['room'], []).append(i)
    for room, ns in marks.items():
        x, y = centre(room)
        r = R[room]
        per = max(1, int(r['width'] * k // 25))
        for j, n in enumerate(ns):
            row, col = divmod(j, per)
            count = min(per, len(ns) - row * per)
            px = x + (col - (count - 1) / 2) * 25
            py = pan[r['level']].rect(r)[3] - 14 - row * 25
            d.ellipse((px - 12, py - 12, px + 12, py + 12), fill=(200, 30, 40), outline='white', width=2)
            d.text((px, py), str(n), font=bold(14), fill='white', anchor='mm')
    x, y = W + 20, 110
    for i, s in enumerate(steps, 1):
        d.ellipse((x, y + 2, x + 28, y + 30), fill=(200, 30, 40))
        d.text((x + 14, y + 16), str(i), font=bold(15), fill='white', anchor='mm')
        text = f"{s['action']} [{NUM[s['room']]}]" + (' (tùy chọn)' if s.get('optional') else '')
        for line in wrap(d, text, font(18), 560):
            d.text((x + 40, y + 4), line, font=font(18), fill=INK); y += 24
        y += 16
    img.save(os.path.join(HERE, f'lo-trinh-chuong-{ch}.png'))

# ---------- trang "bản đồ trong đầu": 5 khu, mỗi khu một hình, một mốc cao, một âm thanh ----------
KHU = [
    ('Khu trước', (246, 222, 160), 'cổng', 'Hàng cau cao bên bể nước', 'xích cổng va nhau', ['g_yard', 'g_tank', 'g_pond', 'g_pomelo']),
    ('Lõi năm gian', (240, 188, 160), 'mái', 'Nóc mái Gian Thờ, cao nhất nhà', 'cột gõ ba tiếng', ['g_hien', 'g_hien_e', 'm_w', 'm_ta', 'm_giua', 'm_huu', 'm_dong', 'b_w', 'b_ta', 'b_giua', 'b_dong']),
    ('Khu sau', (184, 214, 160), 'đa', 'Cây đa cụt', 'chuông nhỏ trên cây đa', ['g_back_w', 'g_back_e', 'g_rear', 'g_herb', 'g_shrine', 'g_grave']),
    ('Khu tây', (172, 204, 232), 'kho', 'Mái Gác Kho Thóc', 'cối xay tự quay', ['g_alleyW', 'g_kyard', 'g_feast', 'g_mill']),
    ('Khu đông', (210, 190, 228), 'vải', 'Sào vải chàm trên Gác Phơi', 'sào tre va nhau lách cách', ['g_alleyE', 'g_dye', 'g_servant', 'g_punish'])]

def hinh(d, kind, x, y, s=1.0):
    """hình vẽ nhỏ của một khu, tâm (x, y), cỡ 80x80 khi s=1"""
    q = lambda *a: [(x + a[i] * s, y + a[i + 1] * s) for i in range(0, len(a), 2)]
    def line(*a, w=6): d.line(q(*a), fill=INK, width=max(2, int(w * s)))
    if kind == 'cổng':
        line(-28, 36, -28, -14); line(28, 36, 28, -14); d.polygon(q(-40, -14, 0, -36, 40, -14), outline=INK, fill=(150, 90, 60)); line(-28, 10, 28, 10, w=3)
    elif kind == 'mái':
        d.polygon(q(-40, -2, -22, -26, 22, -26, 40, -2), fill=(150, 90, 60), outline=INK); line(-40, -2, -46, -14, w=4); line(40, -2, 46, -14, w=4)
        for i in (-32, -19, -6, 7, 20, 32): line(i, -2, i, 30, w=4)
        line(-40, 32, 40, 32)
    elif kind == 'đa':
        line(0, 36, 0, -4, w=14)
        for cx, cy in ((-20, -10), (20, -10), (0, -24)): d.ellipse((*q(cx - 20, cy - 16)[0], *q(cx + 20, cy + 16)[0]), fill=(90, 130, 70), outline=INK)
    elif kind == 'kho':
        d.rectangle((*q(-28, -12)[0], *q(28, 36)[0]), fill=(200, 165, 110), outline=INK, width=3)
        d.polygon(q(-38, -12, 0, -36, 38, -12), fill=(150, 90, 60), outline=INK); d.ellipse((*q(-8, -10)[0], *q(8, 6)[0]), outline=INK, width=3); line(0, 6, 0, 24, w=3)
    else:
        line(-40, -30, 40, -30)
        for i, h in ((-32, 28), (-8, 36), (16, 22)): d.rectangle((*q(i, -28)[0], *q(i + 17, h)[0]), fill=(60, 80, 140), outline=INK)

def mental():
    k = 17
    rs = [r for r in M['rooms'] if r['level'] == 0]
    minx, minz = min(r['x'] for r in rs), min(r['z'] for r in rs)
    pw = int((max(r['x'] + r['width'] for r in rs) - minx) * k)
    ph = int((max(r['z'] + r['depth'] for r in rs) - minz) * k)
    img = Image.new('RGB', (pw + 640, max(ph + 140, 1190)), (250, 248, 243))
    d = ImageDraw.Draw(img)
    d.text((30, 18), 'Bản đồ trong đầu: chỉ cần nhớ 5 khu', font=bold(34), fill=INK)
    d.text((30, 64), 'Bắc ở trên. Lạc thì ngẩng lên tìm mốc cao, đứng yên nghe tiếng.', font=font(20), fill=INK)
    p = Panel(0, k, 30 - minx * k, 110 - minz * k)
    khu_of = {i: z for z in KHU for i in z[5]}
    assert set(khu_of) == {r['id'] for r in rs}, 'khu thiếu hoặc thừa phòng'
    for r in rs: d.rectangle(p.rect(r), fill=khu_of[r['id']][1], outline=(120, 105, 90), width=1)
    spot = {'Khu trước': (31, 53), 'Lõi năm gian': (31, 33), 'Khu sau': (32, 17), 'Khu tây': (7, 35), 'Khu đông': (54, 20)}
    y = 110
    for n, (ten, col, kind, moc, am, ids) in enumerate(KHU, 1):
        cx, cy = p.pt(*spot[ten])
        d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), fill=(255, 253, 245), outline=INK, width=3)
        hinh(d, kind, cx, cy)
        d.text((cx, cy + 64), f'{n}. {ten}', font=bold(20), fill=INK, anchor='mm', stroke_width=4, stroke_fill=(255, 253, 245))
        x = pw + 60
        d.rounded_rectangle((x, y, x + 560, y + 196), 14, fill=col, outline=INK, width=2)
        hinh(d, kind, x + 70, y + 100, 1.2)
        d.text((x + 140, y + 16), f'{n}. {ten}', font=bold(26), fill=INK)
        for j, (dau, chu) in enumerate((('Nhìn thấy:', moc), ('Nghe thấy:', am))):
            d.text((x + 140, y + 60 + j * 64), dau, font=bold(19), fill=INK)
            d.text((x + 140, y + 86 + j * 64), chu, font=font(21), fill=INK)
        y += 212
    img.save(os.path.join(HERE, 'ban-do-trong-dau.png'))

def plain():
    """bản cho người đọc: chỉ số phòng, tên, cửa chính; chữ lớn"""
    rs = [r for r in M['rooms'] if r['level'] == 0]
    k = 30
    minx, minz = min(r['x'] for r in rs), min(r['z'] for r in rs)
    pw = int((max(r['x'] + r['width'] for r in rs) - minx) * k)
    ph = int((max(r['z'] + r['depth'] for r in rs) - minz) * k)
    img = Image.new('RGB', (pw + 660, ph + 150), (250, 248, 243))
    d = ImageDraw.Draw(img)
    d.text((40, 20), 'Mặt đất, bản dễ đọc (Bắc ở trên)', font=bold(40), fill=INK)
    p = Panel(0, k, 40 - minx * k, 100 - minz * k)
    for r in rs:
        box = p.rect(r)
        d.rectangle(box, fill=FILL[r['kind']], outline=INK, width=3)
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        d.text((cx, cy), str(NUM[r['id']]), font=bold(34), fill=INK, anchor='mm')
    for l in L:
        a, b = R[l['from']], R[l['to']]
        if l['type'] in C.VERTICAL or a['level'] != 0 or b['level'] != 0: continue
        x, y = p.pt(*P[l['id']])
        vertical = abs(a['x'] + a['width'] - b['x']) < 1e-6 or abs(b['x'] + b['width'] - a['x']) < 1e-6
        h = 0.65 * k
        d.line((x, y - h, x, y + h) if vertical else (x - h, y, x + h, y), fill=(250, 248, 243), width=10)
    x, y = pw + 80, 100
    for r in sorted(rs, key=lambda r: NUM[r['id']]):
        d.text((x, y), f"{NUM[r['id']]}. {r['name']}", font=font(26), fill=INK); y += 34
    d.text((x, y + 16), 'Chỗ hở trên tường là cửa hoặc lối đi.', font=font(22), fill=INK)
    img.save(os.path.join(HERE, 'mat-bang-de-doc.png'))

plain()
mental()
floor(0, 'mat-bang-tang-0.png'); floor(1, 'mat-bang-tang-gac.png'); floor(-1, 'mat-bang-tang-ham.png')
for ch in range(6): chapter(ch)
print('xong')

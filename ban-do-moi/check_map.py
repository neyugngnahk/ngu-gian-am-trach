#!/usr/bin/env python3
"""Kiểm tra map.json: hình học, liên kết, tiến trình khóa/chìa theo chương, softlock, lối thoát, kết thúc.
Chạy: python check_map.py"""
import json, math, os, sys, heapq
sys.stdout.reconfigure(encoding='utf-8')
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'map.json'), encoding='utf-8'))
R = {r['id']: r for r in M['rooms']}
L = M['links']
VERTICAL = {'ladder', 'trapdoor', 'drop', 'rope', 'hatch'}
errors = []
def err(m): errors.append(m)

# ---------- 1. hình học ----------
def box(r): return r['x'], r['z'], r['x'] + r['width'], r['z'] + r['depth']
def overlap(a, b):
    a, b = box(a), box(b)
    return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
if len(R) != len(M['rooms']): err('trùng id phòng')
ids = list(R)
for i, a in enumerate(ids):
    for b in ids[i + 1:]:
        if R[a]['level'] == R[b]['level']:
            w, d = overlap(R[a], R[b])
            if w > 1e-6 and d > 1e-6: err(f'chồng nhau: {a} {b}')
for r in R.values():
    short, long_ = sorted((r['width'], r['depth']))
    if r['kind'] == 'corridor' and short < 1.4: err(f"hành lang hẹp: {r['id']}")
    if r['kind'] in ('room', 'loft') and (short < 5 or long_ < 6): err(f"phòng nhỏ hơn 5x6: {r['id']}")

def portal(l):
    """điểm đi qua của liên kết (x, z), hoặc None nếu không kề nhau"""
    a, b = R[l['from']], R[l['to']]
    A, B = box(a), box(b)
    w, d = overlap(a, b)
    t = l.get('at', 0.5)
    if l['type'] in VERTICAL:
        if w < -1e-6 or d < -1e-6: return None
        return (max(A[0], B[0]) + w / 2, max(A[1], B[1]) + d / 2)
    if a['level'] != b['level']: return None
    if abs(w) < 1e-6 and d >= 1.2:
        return (max(A[0], B[0]), max(A[1], B[1]) + 0.6 + (d - 1.2) * t)
    if abs(d) < 1e-6 and w >= 1.2:
        return (max(A[0], B[0]) + 0.6 + (w - 1.2) * t, max(A[1], B[1]))
    return None
P = {}
for l in L:
    if l['from'] not in R or l['to'] not in R: err(f"liên kết tới phòng lạ: {l['id']}"); continue
    p = portal(l)
    if p is None: err(f"liên kết không kề nhau: {l['id']} {l['from']}->{l['to']}")
    P[l['id']] = p or (0, 0)
if errors:
    print('\n'.join(errors)); sys.exit(1)

# ---------- 2. đi lại ----------
def passable(l, src, flags, here):
    if l.get('oneway') and src != l['from']: return False
    if l.get('sealed_by') in flags and l.get('unsealed_by') not in flags: return False
    # đóng một chiều: chỉ chặn hướng ngược (to -> from), ví dụ thang huyệt gãy
    if src == l['to'] and l.get('up_sealed_by') in flags and l.get('up_unsealed_by') not in flags: return False
    if any(q not in flags for q in l.get('requires', [])): return False
    if l['type'] == 'bolt' and 'bolt:' + l['id'] not in flags and here != l['bolt_from']: return False
    return True
ADJ = {r: [] for r in R}
for l in L:
    ADJ[l['from']].append((l['to'], l)); ADJ[l['to']].append((l['from'], l))
def neighbours(room, flags):
    for b, l in ADJ[room]:
        if passable(l, room, flags, room): yield b, l
def reach(start, flags):
    seen, stack = {start}, [start]
    while stack:
        for b, _ in neighbours(stack.pop(), flags):
            if b not in seen: seen.add(b); stack.append(b)
    return seen
def states(start, flags):
    """Mọi (phòng, then đã mở) người chơi có thể ở: đi qua phòng có then là mở then và then mở luôn."""
    def opened(room, have):
        return have | {'bolt:' + l['id'] for l in L if l['type'] == 'bolt' and l['bolt_from'] == room}
    first = (start, frozenset(opened(start, set())))
    seen, stack = {first}, [first]
    while stack:
        room, bolts = stack.pop()
        for b, _ in neighbours(room, flags | bolts):
            st = (b, frozenset(opened(b, set(bolts))))
            if st not in seen: seen.add(st); stack.append(st)
    return seen
def centre(i): r = R[i]; return (r['x'] + r['width'] / 2, r['z'] + r['depth'] / 2)
def shortest(start, pos, goal, flags):
    """Dijkstra trên các cửa. Trả (mét, [phòng...], điểm cuối) hoặc None."""
    if start == goal: return math.dist(pos, centre(goal)), [start], centre(goal)
    q, best, n = [(0.0, 0, start, pos, [start], False)], {}, 0
    while q:
        d, _, room, p, path, done = heapq.heappop(q)
        if done: return d, path, centre(goal)
        if (room, p) in best: continue
        best[(room, p)] = d
        if room == goal:
            n += 1; heapq.heappush(q, (d + math.dist(p, centre(goal)), n, room, p, path, True)); continue
        for b, l in neighbours(room, flags):
            cost = math.dist(p, P[l['id']]) + (4.0 if l['type'] in VERTICAL else 0)
            n += 1; heapq.heappush(q, (d + cost, n, b, P[l['id']], path + [b], False))
    return None
def open_bolts(rooms, flags):
    for l in L:
        if l['type'] == 'bolt' and l['bolt_from'] in rooms: flags.add('bolt:' + l['id'])

# ---------- 3. mô phỏng ----------
def simulate(with_optional):
    flags, here = set(), M['meta']['start']
    pos = centre(here)
    dist, route, snap = {}, {}, {}
    todo = [s for s in M['steps'] if with_optional or not s.get('optional')]
    last_ch = 0
    for i, s in enumerate(todo):
        ch = s['chapter']
        if ch < last_ch: err(f"sai thứ tự chương ở bước {s['id']}")
        last_ch = ch
        # softlock: từ mọi chỗ còn đi tới được vẫn phải tới được mục tiêu kế tiếp
        worst = {}
        for r, bolts in sorted(states(here, flags), key=lambda st: len(st[1])):
            # tập then nhỏ hơn là trường hợp xấu hơn, không cần thử tập lớn chứa nó
            if not any(o <= bolts for o in worst.get(r, [])): worst.setdefault(r, []).append(bolts)
        for r, bolts in [(r, b) for r, sets_ in worst.items() for b in sets_]:
            if s['room'] not in reach(r, flags | bolts):
                err(f"softlock trước bước {s['id']}: kẹt ở {r}")
        res = shortest(here, pos, s['room'], flags)
        if res is None:
            err(f"không tới được {s['room']} ở bước {s['id']}"); return flags, dist, route, snap
        d, path, pos = res
        open_bolts(path, flags)
        dist[ch] = dist.get(ch, 0) + d
        rt = route.setdefault(ch, [here])
        rt.extend(path[1:])
        here = s['room']
        miss = [n for n in s.get('needs', []) if n not in flags]
        if miss: err(f"bước {s['id']} thiếu {miss}")
        snap[s['id']] = (here, set(flags), pos)
        flags.update(s.get('gives', [])); flags.update(s.get('sets', []))
    return flags, dist, route, snap

flags_all, dist_all, route_all, snap_all = simulate(True)
flags_min, dist_min, route_min, snap_min = simulate(False)
if errors:
    print('\n'.join(errors[:40])); sys.exit(1)

# vòng nến đúng thứ tự
order = [f for s in M['steps'] for f in s.get('sets', []) if f.startswith('ring')]
if order != ['ring1', 'ring2', 'ring3', 'ring4', 'ring5']: err(f'thứ tự vòng nến sai: {order}')
# đồ vật khớp bước
for it in M['items']:
    st = next(s for s in M['steps'] if s['id'] == it['step'])
    if st['room'] != it['room'] or it['id'] not in st['gives']: err(f"đồ vật lệch: {it['id']}")
# khóa chương: phòng chính của chương sau không được tới sớm (xét mọi nơi đi lang thang được)
FIRST = {'m_w': 1, 'b_w': 1, 'm_dong': 2, 'b_dong': 2, 'u_kcellar': 2, 'm_ta': 3, 'b_ta': 3, 'm_huu': 4, 'a_r_giua': 4, 'm_giua': 5, 'u_tomb': 5, 'g_shrine': 5, 'u_crypt': 5}
for snap in (snap_all, snap_min):
    for st in M['steps']:
        if st['id'] not in snap: continue
        here, fl, _ = snap[st['id']]
        fl = set(fl); seen = reach(here, fl); open_bolts(seen, fl); seen = reach(here, fl)
        early = sorted(r for r, c in FIRST.items() if c > st['chapter'] and r in seen)
        if early: err(f"mở sớm ở bước {st['id']} (ch.{st['chapter']}): {early}")
# vật tùy chọn còn lấy lại được tới ngay trước khi mở Huyệt
here, fl, _ = snap_min['hatch']
ok = reach(here, fl)
for it in M['items']:
    if it['optional'] and it['room'] not in ok and it['room'] != 'u_tomb':
        err(f"bỏ lỡ vĩnh viễn: {it['id']}")
# kết thúc
end_report = []
for e in M['endings']:
    for label, snap in (('đủ vật', snap_all), ('chỉ đường chính', snap_min)):
        here, fl, _ = snap[e['at_step']]
        fl = fl | set(next(s for s in M['steps'] if s['id'] == e['at_step']).get('gives', []))
        got = e['room'] in reach(here, fl) and all(q in fl for q in e['requires'])
        end_report.append((e['name'], label, got))
        opt_items = {i['id'] for i in M['items'] if i['optional']}
        expect = label == 'đủ vật' or not (set(e['requires']) & opt_items)
        if got != expect: err(f"kết thúc {e['id']} ({label}): {got}, mong đợi {expect}")
# vùng đuổi: ít nhất 2 cửa thoát
chase_report = []
for c in M['chases']:
    _, fl, _ = snap_all[c['step']]
    fl = set(fl)
    z = set(c['rooms'])
    exits = {l['id'] for r in z for b, l in neighbours(r, fl) if b not in z}
    chase_report.append((c['name'], len(exits)))
    if len(exits) < 2: err(f"vùng đuổi {c['name']} chỉ có {len(exits)} lối")
# ngõ cụt phải có chỗ nấp hoặc phần thưởng
hide = {h['room'] for h in M['hiding_spots']}
reward = {s['room'] for s in M['steps']}
for r in R:
    deg = {(l['to'] if l['from'] == r else l['from']) for l in L if r in (l['from'], l['to'])}
    if len(deg) == 0: err(f'phòng cô lập: {r}')
    if len(deg) == 1 and r not in hide | reward: err(f'ngõ cụt trống: {r}')
# mọi phòng tới được ở trạng thái cuối trước khi niêm
_, fl, _ = snap_all['choice']
fl = set(fl); open_bolts(R, fl)
# chỗ sập hẳn sau lưng (gác rơm, gác kho) được tính là đã tới nếu nằm trên lộ trình
unreached = set(R) - reach('m_giua', fl) - {r for rt in route_all.values() for r in rt}
if unreached: err(f'phòng không bao giờ tới được: {sorted(unreached)}')

if errors:
    print('\n'.join(errors)); sys.exit(1)

# ---------- báo cáo ----------
levels = sorted({r['level'] for r in R.values()})
print(f"Phòng/không gian: {len(R)} trên {len(levels)} tầng; liên kết: {len(L)}")
tg = tw = 0
for lv in levels:
    rs = [r for r in R.values() if r['level'] == lv]
    g = sum(r['width'] * r['depth'] for r in rs); w = g - sum(r['blocked_m2'] for r in rs)
    tg += g; tw += w
    print(f"  tầng {lv:+d}: {len(rs):2d} không gian, sàn {g:6.0f} m2, đi được ước tính {w:6.0f} m2")
cur = M['meta']['current_walkable_m2']['total']
print(f"  tổng: sàn {tg:.0f} m2, đi được ước tính {tw:.0f} m2; hiện tại {cur:.0f} m2 (x{tw / cur:.1f})")
names = ['Mở đầu', 'Ch.1', 'Ch.2', 'Ch.3', 'Ch.4', 'Ch.5']
print('Quãng đi ngắn nhất theo thứ tự mục tiêu (người chơi thật sẽ đi dài hơn):')
for ch in sorted(dist_all):
    levs = sorted({R[r]['level'] for r in route_all[ch]})
    print(f"  {names[ch]:7s}: đủ tùy chọn {dist_all[ch]:5.0f} m | đường chính {dist_min[ch]:5.0f} m | {len(set(route_all[ch]))} không gian, tầng {levs}")
print(f"  tổng   : {sum(dist_all.values()):.0f} m | {sum(dist_min.values()):.0f} m")
print('Vùng đuổi (số lối thoát):', ', '.join(f'{n}={k}' for n, k in chase_report))
print('Kết thúc:')
for n, label, got in end_report: print(f"  [{'x' if got else ' '}] {n} - {label}")
print('ĐẠT: không chồng phòng, liên kết hợp lệ, không mở chương sớm, không softlock dọc lộ trình, vật tùy chọn lấy lại được.')

def routes():
    return route_all, dist_all

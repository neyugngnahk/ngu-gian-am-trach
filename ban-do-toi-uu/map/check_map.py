#!/usr/bin/env python3
"""Kiểm map.json: hình học, vật cản, cửa/khóa, chơi sai thứ tự (duyệt hết trạng thái), luật cứng của BRIEF.md.
Chạy: python check_map.py            (báo cáo)
      python check_map.py --lo-trinh (in thêm lộ trình từng chương)"""
import json, math, os, sys, heapq, collections, functools
sys.stdout.reconfigure(encoding='utf-8')
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'map.json'), encoding='utf-8'))
R = {r['id']: r for r in M['rooms']}
L = M['links']
ST = M['steps']
BY = {s['id']: s for s in ST}
VERTICAL = {'ladder', 'trapdoor', 'drop', 'rope', 'hatch'}
NAMES = ['Mở đầu', 'Ch.1', 'Ch.2', 'Ch.3', 'Ch.4', 'Ch.5']
errors = []
def err(m): errors.append(m)
def stop():
    if errors: print('\n'.join(errors[:40])); sys.exit(1)

# ---------- 1. hình học và vật cản ----------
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
    for o in r.get('blockers', []):
        if o['x'] < -1e-6 or o['z'] < -1e-6 or o['x'] + o['w'] > r['width'] + 1e-6 or o['z'] + o['d'] > r['depth'] + 1e-6:
            err(f"vật cản ngoài phòng: {r['id']} {o['label']}")
def portal(l):
    a, b = R[l['from']], R[l['to']]
    A, B = box(a), box(b)
    w, d = overlap(a, b)
    t = l.get('at', 0.5)
    if l['type'] in VERTICAL:
        if w < -1e-6 or d < -1e-6: return None
        return (max(A[0], B[0]) + w / 2, max(A[1], B[1]) + d / 2)
    if a['level'] != b['level']: return None
    if abs(w) < 1e-6 and d >= 1.2: return (max(A[0], B[0]), max(A[1], B[1]) + 0.6 + (d - 1.2) * t)
    if abs(d) < 1e-6 and w >= 1.2: return (max(A[0], B[0]) + 0.6 + (w - 1.2) * t, max(A[1], B[1]))
P = {}
for l in L:
    if l['from'] not in R or l['to'] not in R: err(f"liên kết tới phòng lạ: {l['id']}"); continue
    p = portal(l)
    if p is None: err(f"liên kết không kề nhau: {l['id']} {l['from']}->{l['to']}")
    P[l['id']] = p or (0, 0)
stop()

def rects(room, grow):
    r = R[room]
    return [(r['x'] + o['x'] - grow, r['z'] + o['z'] - grow, r['x'] + o['x'] + o['w'] + grow, r['z'] + o['z'] + o['d'] + grow)
            for o in r.get('blockers', [])]
def crosses(p, q, b):
    """đoạn p-q có đi xuyên hình chữ nhật b không (Liang-Barsky)"""
    t0, t1 = 0.0, 1.0
    for k in (0, 1):
        d = q[k] - p[k]
        if abs(d) < 1e-9:
            if not b[k] < p[k] < b[k + 2]: return False
        else:
            u, v = sorted(((b[k] - p[k]) / d, (b[k + 2] - p[k]) / d))
            t0, t1 = max(t0, u), min(t1, v)
    return t1 - t0 > 1e-9
@functools.lru_cache(maxsize=None)
def walk(room, p, q):
    """quãng đi trong một phòng, vòng qua vật cản"""
    solid = rects(room, 0.3)
    free = lambda a, b: not any(crosses(a, b, s) for s in solid)
    if free(p, q): return math.dist(p, q)
    x0, z0, x1, z1 = box(R[room])
    nodes = [p, q] + [(x, z) for a, b, c, d in rects(room, 0.35) for x in (a, c) for z in (b, d) if x0 <= x <= x1 and z0 <= z <= z1]
    todo, done = [(0.0, p)], set()
    while todo:
        d, a = heapq.heappop(todo)
        if a == q: return d
        if a in done: continue
        done.add(a)
        for b in nodes:
            if b not in done and free(a, b): heapq.heappush(todo, (d + math.dist(a, b), b))
    return math.inf
def centre(i):
    """điểm đứng giữa phòng; nếu giữa phòng là vật cản thì dịch ra cạnh nó"""
    r = R[i]; c = (r['x'] + r['width'] / 2, r['z'] + r['depth'] / 2)
    for a, b, x, d in rects(i, 0.4):
        if a < c[0] < x and b < c[1] < d: c = (c[0], d)
    return c
for i in R:
    pts = [P[l['id']] for l in L if i in (l['from'], l['to'])]
    for p in pts + [centre(i)]:
        if walk(i, pts[0], p) == math.inf: err(f'vật cản bịt lối trong {i}')
    for p in pts:
        if any(a < p[0] < x and b < p[1] < d for a, b, x, d in rects(i, 0.6)): err(f'vật cản chặn cửa trong {i}')
stop()
# cảnh nhìn từ trên xuống chỉ hợp lệ khi phòng bị nhìn nằm ngay dưới
for v in M['views']:
    for s in v['sees']:
        w, d = overlap(R[v['from']], R[s])
        if not (R[v['from']]['level'] > R[s]['level'] and w > 0 and d > 0): err(f"cảnh nhìn sai: {v['from']} không ở trên {s}")

# ---------- 2. đi lại ----------
def passable(l, src, flags):
    if l.get('oneway') and src != l['from']: return False
    if l.get('sealed_by') in flags and l.get('unsealed_by') not in flags: return False
    if src == l['to'] and l.get('up_sealed_by') in flags and l.get('up_unsealed_by') not in flags: return False
    if any(q not in flags for q in l.get('requires', [])): return False
    if l['type'] == 'bolt' and 'bolt:' + l['id'] not in flags and src != l['bolt_from']: return False
    return True
ADJ = {r: [] for r in R}
for l in L:
    ADJ[l['from']].append((l['to'], l)); ADJ[l['to']].append((l['from'], l))
BOLTS = {r: frozenset('bolt:' + l['id'] for l in L if l['type'] == 'bolt' and l['bolt_from'] == r) for r in R}
def shortest(start, pos, goal, flags):
    """Trả (mét, [phòng...], điểm cuối) hoặc None; đi qua phòng có then là mở then."""
    flags = frozenset(flags) | BOLTS[start]
    q, best, n = [(0.0, 0, start, pos, [start], flags, False)], set(), 0
    while q:
        d, _, room, p, path, fl, done = heapq.heappop(q)
        if done: return d, path, p
        if (room, p, fl) in best: continue
        best.add((room, p, fl))
        if room == goal:
            n += 1; c = centre(goal)
            heapq.heappush(q, (d + walk(room, p, c), n, room, c, path, fl, True)); continue
        for b, l in ADJ[room]:
            if not passable(l, room, fl): continue
            cost = walk(room, p, P[l['id']]) + (4.0 if l['type'] in VERTICAL else 0)
            n += 1; heapq.heappush(q, (d + cost, n, b, P[l['id']], path + [b], fl | BOLTS[b], False))

# ---------- 3. đi đúng thứ tự: đo đường ----------
def effects(s): return set(s.get('gives', [])) | set(s.get('sets', [])) | {'did:' + s['id']}
def simulate(with_pages):
    here = M['meta']['start']; pos = centre(here); flags = set(BOLTS[here])
    legs = []
    for s in ST:
        if s.get('optional') and not s.get('ending') and not with_pages: continue
        res = shortest(here, pos, s['room'], flags)
        if res is None: err(f"không tới được {s['room']} ở bước {s['id']}"); stop()
        d, path, pos = res
        for r in path: flags |= BOLTS[r]
        here = s['room']
        miss = [n for n in s.get('needs', []) if n not in flags]
        if miss: err(f"bước {s['id']} thiếu {miss}")
        legs.append((s, d, path, set(flags)))
        flags |= effects(s)
        if s.get('warp'): here = s['warp']; pos = centre(here); flags |= BOLTS[here]
    return legs, flags
legs_all, _ = simulate(True)
legs_min, flags_end = simulate(False)
stop()
order = [f for s in ST for f in s.get('sets', []) if f.startswith('ring')]
if order != ['ring1', 'ring2', 'ring3', 'ring4', 'ring5']: err(f'thứ tự vòng nến sai: {order}')
for it in M['items']:
    s = BY[it['step']]
    if s['room'] != it['room'] or it['id'] not in s['gives']: err(f"đồ vật lệch: {it['id']}")

# ---------- 4. chơi sai thứ tự: duyệt MỌI trạng thái người chơi có thể tạo ra ----------
# trạng thái = (phòng đang đứng, tập bước đã làm, tập then đã mở). Bỏ 3 trang sổ (không mở cửa nào).
PLAY = [s for s in ST if not s.get('optional') or s.get('ending')]
BIT = {s['id']: 1 << i for i, s in enumerate(PLAY)}
TRUE_SET = set(next(e for e in M['endings'] if e['id'] == 'nghich_tran')['requires'])
@functools.lru_cache(maxsize=None)
def flags_of(done):
    f = set()
    for s in PLAY:
        if done & BIT[s['id']]: f |= effects(s)
    return frozenset(f)
here0 = M['meta']['start']
first = (here0, 0, BOLTS[here0])
index, states, back, todo = {first: 0}, [first], [[]], [0]
while todo:
    i = todo.pop()
    room, done, bolts = states[i]
    f = flags_of(done)
    nxt = [(b, done, bolts | BOLTS[b]) for b, l in ADJ[room] if passable(l, room, f | bolts)]
    for s in PLAY:
        if s['room'] == room and not done & BIT[s['id']] and all(n in f for n in s.get('needs', [])):
            to = s.get('warp', room)
            nxt.append((to, done | BIT[s['id']], bolts | BOLTS[to]))
    for t in nxt:
        j = index.get(t)
        if j is None:
            j = index[t] = len(states); states.append(t); back.append([]); todo.append(j)
        back[j].append(i)
    if len(states) > 3_000_000: err('quá nhiều trạng thái'); stop()
def can_reach(goal):
    seen = {i for i, st in enumerate(states) if goal(st)}
    todo = list(seen)
    while todo:
        for j in back[todo.pop()]:
            if j not in seen: seen.add(j); todo.append(j)
    return seen
dawn = lambda st: st[1] & BIT['dawn']
# một kết thúc: rạng đông, hoặc đã tới hương án mà thiếu đồ (chọn kết thúc khác)
any_end = can_reach(lambda st: dawn(st) or (st[1] & BIT['choice'] and not TRUE_SET <= flags_of(st[1])))
true_end = can_reach(dawn)
stuck = [states[i] for i in range(len(states)) if i not in any_end]
if stuck:
    room, done, _ = stuck[0]
    err(f"softlock: {len(stuck)} trạng thái, ví dụ ở {room}, sau bước {[s['id'] for s in PLAY if done & BIT[s['id']]][-3:]}")
lost = [states[i] for i in range(len(states)) if i not in true_end and not states[i][1] & BIT['hatch']]
if lost: err(f'trước khi mở Huyệt đã mất True Ending: {len(lost)} trạng thái, ví dụ ở {lost[0][0]}')
main = [s['id'] for s in ST if not s.get('optional')]
for st in states:
    if dawn(st) and not all(st[1] & BIT[m] for m in main): err('tới rạng đông mà bỏ qua bước bắt buộc'); break
# không tới phòng chương sau quá sớm
FIRST = {'b_w': 1, 'm_dong': 2, 'b_dong': 2, 'u_rice': 2, 'm_ta': 3, 'b_ta': 3, 'm_huu': 4, 'a_mai_giua': 4, 'm_giua': 5, 'u_tomb': 5, 'g_shrine': 5, 'u_crypt': 5}
early = set()
for room, done, _ in states:
    if room in FIRST:
        ch = max([s['chapter'] + (1 if s.get('sets', [''])[0].startswith(('ring', 'thiencan')) else 0) for s in PLAY if done & BIT[s['id']]], default=0)
        if FIRST[room] > ch: early.add((room, ch))
if early: err(f'vào được phòng chương sau quá sớm: {sorted(early)}')
stop()

# ---------- 5. luật cứng của đề bài ----------
corr = [r for r in R.values() if r['kind'] == 'corridor']
rooms_ = [r for r in R.values() if r['kind'] != 'corridor']
if not 34 <= len(R) <= 42: err(f'luật 1: {len(R)} không gian, cần 34-42')
if len(corr) > 6: err(f'luật 1: {len(corr)} hành lang/ngõ, tối đa 6')
must = {s['room'] for s in ST if not s.get('optional')}
for r in rooms_:
    if r['id'] not in must: err(f"luật 2: {r['id']} không có tương tác bắt buộc")
for r in corr:
    if not r.get('role'): err(f"luật 2: hành lang {r['id']} không có vai trò")
if len({r.get('story') for r in R.values()}) != len(R): err('luật 2: thiếu hoặc trùng nội dung truyện riêng')
if BY.get('grave3', {}).get('room') != 'g_grave' or BY['grave3'].get('optional') or 'did:grave3' not in BY['choice']['needs']:
    err('thiếu bước bắt buộc ở mộ thứ ba trước khi chọn kết thúc')
# hai cảnh bị nhốt: ngay sau bước đó không còn đường ra khỏi phòng
for sid in ('visitor', 'screens'):
    f = next(f for s, _, _, f in legs_min if s['id'] == sid) | effects(BY[sid])
    room = BY[sid]['room']
    seen, todo = {room}, [room]
    while todo:
        x = todo.pop()
        for b, l in ADJ[x]:
            if b not in seen and passable(l, x, f): seen.add(b); todo.append(b)
    inside = {'visitor': {'m_dong', 'b_dong'}, 'screens': {'m_huu'}}[sid]
    if not seen <= inside: err(f'cảnh nhốt sau bước {sid} không nhốt được: còn ra tới {sorted(seen - inside)[:4]}')
on_min = {r for _, _, p, _ in legs_min for r in p}
if set(R) - on_min: err(f'luật 3: ngoài mọi lộ trình bắt buộc: {sorted(set(R) - on_min)}')

def chapter_report(legs):
    out, visits, raw, era, here, ch = {}, {}, {}, None, M['meta']['start'], None
    flags = set(BOLTS[here])
    for s, d, path, fl in legs:
        if s['chapter'] != ch:
            ch = s['chapter']; visits = {here: 1}; raw = {here: 1}
            rec = out[ch] = dict(dist=0, over={}, raw_over={}, used=set(), nodes=set(), short=[], levels=set(), route=[[None, [here]]])
            start = set(flags)
            def was_open(l, f=start):
                if l['type'] == 'bolt' and 'bolt:' + l['id'] not in f: return False
                if l.get('sealed_by') in f and l.get('unsealed_by') not in f: return False
                return all(q in f for q in l.get('requires', []))
            closed = {l['id'] for l in L if l.get('shortcut') and not was_open(l)}
        if s.get('era') != era:                # hiện tại <-> ký ức 1906: cả nhà là trạng thái khác
            era = s.get('era'); visits = {here: 1}; raw = {here: 1}
            rec['route'].append([era, [here]])
        rec['dist'] += d
        for a, b in zip(path, path[1:]):
            l = next(l for l in L if {l['from'], l['to']} == {a, b})
            rec['used'].add(l['id']); rec['nodes'] |= {a, b}
            if l['id'] in closed and l['id'] not in rec['short']: rec['short'].append(l['id'])
            for book, key in ((visits, 'over'), (raw, 'raw_over')):
                book[b] = book.get(b, 0) + 1
                if book[b] > 2: rec[key][b] = max(book[b], rec[key].get(b, 0))
            rec['route'][-1][1].append(b)
        rec['levels'] |= {R[x]['level'] for x in path}
        for r in s.get('changes', {}): visits.pop(r, None)
        here = s['room']; flags = fl | effects(s)
        if s.get('warp'):
            here = s['warp']; visits[here] = visits.get(here, 0) + 1; raw[here] = raw.get(here, 0) + 1
            rec['route'][-1][1].append('~' + here)
    for c, v in out.items():
        v['loop'] = len(v['used']) - len(v['nodes']) + 1
        if v['loop'] < 1: err(f'luật 4: chương {c} không có đường vòng')
        if not v['short']: err(f'luật 4: chương {c} không mở và đi đường tắt nào')
        if c and len(v['levels']) < 2: err(f'luật 4: chương {c} không đổi tầng')
        if v['over']: err(f"luật 4: chương {c} đi quá 2 lần khi phòng chưa đổi trạng thái: {v['over']}")
    return out
rule4 = chapter_report(legs_min)
rule4_all = chapter_report(legs_all)
def span(legs, a, b):
    i = [s['id'] for s, *_ in legs]
    return sum(d for _, d, _, _ in legs[i.index(a) + 1: i.index(b) + 1])
ext = max(span(x, 'out5', 'out1') for x in (legs_all, legs_min))
ext_full = max(span(x, 'ring5', 'powder') for x in (legs_all, legs_min))
if ext_full > 320: err(f'luật 7: đoạn dập nến + rải thuốc {ext_full:.0f} m > 320 m')
stop()

# kết thúc
end_report = []
for e in M['endings']:
    got = [states[i] for i in range(len(states)) if states[i][0] == e['room'] and states[i][1] & BIT[e['at_step'] if e['at_step'] in BIT else 'choice']]
    need = set(e['requires'])
    pages = {i['id'] for i in M['items'] if i['optional'] and i['id'].startswith('Trang')}
    ok = any(need - pages <= flags_of(d) for _, d, _ in got)
    if not ok: err(f"kết thúc {e['id']} không đạt được")
    end_report.append(e['name'])
stop()

# trang sổ (tùy chọn) còn lấy được cho tới ngay trước khi mở Huyệt
for it in M['items']:
    if it['id'].startswith('Trang') and BY[it['step']]['chapter'] < 5:
        ok = {i for i, st in enumerate(states) if st[0] == it['room'] and not st[1] & BIT['hatch']}
        todo = list(ok)
        while todo:
            for j in back[todo.pop()]:
                if j not in ok: ok.add(j); todo.append(j)
        if any(i not in ok and st[1] & BIT['khai'] and not st[1] & BIT['hatch'] for i, st in enumerate(states)):
            err(f"bỏ lỡ vĩnh viễn: {it['id']}")
# vùng đuổi có ít nhất 2 lối thoát; ngõ cụt phải có chỗ nấp hoặc việc làm
chase_report = []
for c in M['chases']:
    fl = next(f for s, _, _, f in legs_all if s['id'] == c['step'])
    z = set(c['rooms'])
    exits = {l['id'] for r in z for b, l in ADJ[r] if b not in z and passable(l, r, fl | BOLTS[r])}
    chase_report.append(f"{c['name']}={len(exits)}")
    if len(exits) < 2: err(f"vùng đuổi {c['name']} chỉ có {len(exits)} lối")
hide = {h['room'] for h in M['hiding_spots']}
for r in R:
    deg = len(ADJ[r])
    if deg == 0: err(f'phòng cô lập: {r}')
    if deg == 1 and r not in hide | {s['room'] for s in ST}: err(f'ngõ cụt trống: {r}')
stop()

route_all = {c: [r for _, seg in v['route'] for r in seg] for c, v in rule4_all.items()}
dist_all = {c: v['dist'] for c, v in rule4_all.items()}

# ---------- báo cáo ----------
levels = sorted({r['level'] for r in R.values()})
print(f"{len(R)} không gian trên {len(levels)} tầng; {len(L)} liên kết; {sum(len(r.get('blockers', [])) for r in R.values())} vật cản")
print('Quãng đi ngắn nhất, đã vòng qua vật cản (đủ tùy chọn | đường chính):')
for c in sorted(rule4):
    print(f"  {NAMES[c]:7s}: {rule4_all[c]['dist']:4.0f} m | {rule4[c]['dist']:4.0f} m")
print(f"  tổng   : {sum(dist_all.values()):4.0f} m | {sum(v['dist'] for v in rule4.values()):4.0f} m")
print(f"Chơi sai thứ tự: duyệt {len(states)} trạng thái; 0 softlock; 0 đường tới rạng đông bỏ bước; trước khi mở Huyệt luôn còn True Ending được")
print(f'Kết thúc đạt được: {len(end_report)}/4 (Khế Ước cần thêm 3 trang sổ nhặt trước khi mở Huyệt)')
print(f'Luật 1: {len(R)} = {len(rooms_)} phòng/sân/gác + {len(corr)} hành lang/ngõ')
print(f'Luật 2: {len(rooms_)}/{len(rooms_)} phòng có tương tác bắt buộc; {len(corr)}/{len(corr)} hành lang có vai trò')
print(f'Luật 3: {len(on_min)}/{len(R)} không gian trên lộ trình bắt buộc')
print('Luật 4 (vòng | đường tắt mới đã đi | tầng | phòng vào >2 lần nếu KHÔNG tính thay đổi đã khai):')
for c, v in rule4.items():
    print(f"  {NAMES[c]:7s}: {v['loop']} | {','.join(v['short'])} | {sorted(v['levels'])} | {v['raw_over'] or 'không có'}")
decl = sum(len(s.get('changes', {})) for s in ST)
print(f'  số thay đổi trạng thái đã khai (mỗi cái có mô tả điều nhìn thấy): {decl}')
print(f'Luật 7: dập 5->1 = {ext:.0f} m; tính cả đi rải thuốc = {ext_full:.0f} m (tối đa 320)')
print('Vùng đuổi (số lối thoát):', ', '.join(chase_report))
print('ĐẠT')
if '--lo-trinh' in sys.argv:
    for c, v in rule4.items():
        print(NAMES[c])
        for era, seg in v['route']:
            if len(seg) > 1: print(f"  {'1906' if era else 'nay '}: " + ' -> '.join(seg))

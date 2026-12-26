#!/usr/bin/env python3
"""Kiểm độc lập (vòng 1), không dùng check_map.py. Chạy: python vong-1-kiem.py"""
import json, re, math, random, heapq, sys, collections, os
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
M = json.load(open(D + '/map/map.json', encoding='utf-8'))
S = open(D + '/story/kich-ban.md', encoding='utf-8').read()
R = {r['id']: r for r in M['rooms']}; L = M['links']; ST = M['steps']; byid = {s['id']: s for s in ST}

def ok(l, src, f):
    other = l['to'] if src == l['from'] else l['from']
    if l.get('oneway') and src != l['from']: return False
    if l.get('sealed_by') in f and l.get('unsealed_by') not in f: return False
    if src == l['to'] and l.get('up_sealed_by') in f and l.get('up_unsealed_by') not in f: return False
    if any(q not in f for q in l.get('requires', [])): return False
    if l['type'] == 'bolt' and 'bolt:' + l['id'] not in f and src != l['bolt_from']: return False
    return True
def nb(r, f):
    for l in L:
        for a, b in ((l['from'], l['to']), (l['to'], l['from'])):
            if a == r and ok(l, r, f): yield b, l
def enter(r, f):
    f |= {'bolt:' + l['id'] for l in L if l['type'] == 'bolt' and l['bolt_from'] == r}
def closure(r, f):
    """đi lang thang hết mức: trả (phòng tới được, cờ then đã mở). Đi được hai chiều thì cộng dồn then."""
    f = set(f); seen = {r}; st = [r]; enter(r, f)
    while st:
        x = st.pop()
        for b, _ in nb(x, f):
            if b not in seen: seen.add(b); st.append(b); enter(b, f)
    return seen, f
def path(a, goal, f):
    """BFS trên trạng thái (phòng, then đã mở)."""
    f = set(f); enter(a, f)
    q = collections.deque([(a, frozenset(f), [a])]); seen = {(a, frozenset(f))}
    while q:
        r, g, p = q.popleft()
        if r == goal: return p, g
        for b, _ in nb(r, g):
            h = set(g); enter(b, h); k = (b, frozenset(h))
            if k not in seen: seen.add(k); q.append((b, k[1], p + [b]))
def do(s, f):
    f.update(s.get('gives', [])); f.update(s.get('sets', [])); f.add('did:' + s['id'])

print('== A. Đường đi ghi trong kịch bản, đi đúng thứ tự trên bản đồ ==')
chap = -1; f = set(); here = M['meta']['start']
parts = re.split(r'\n## (?=\d)', S)
ci = {'4.': 0, '5.': 1, '6.': 2, '7.': 3, '8.': 4, '9.': 5}
for p in parts:
    k = p[:2]
    if k not in ci: continue
    c = ci[k]; block = p.split('**Đường đi:**')[1].split('\n###')[0]
    seq = []
    for line in block.strip().split('\n'):
        ids = re.findall(r'[gmbau]_\w+', line)
        if ids and seq and seq[-1] == ids[0]: ids = ids[1:]
        seq += ids
    pend = [s for s in ST if s['chapter'] == c]
    if seq[0] != here: print(f'  ch{c}: bắt đầu {seq[0]} nhưng chương trước kết thúc ở {here}')
    used = []
    def run():
        while pend and pend[0]['room'] == here: s = pend.pop(0); do(s, f)
    enter(here, f); run()
    for nxt in seq[1:]:
        ls = [l for b, l in nb(here, f) if b == nxt]
        if not ls:
            raw = [l['id'] for l in L if {l['from'], l['to']} == {here, nxt}]
            print(f'  ch{c}: KHÔNG đi được {here} -> {nxt} (cửa {raw or "không có"}) trước bước {pend[0]["id"] if pend else "-"}')
        else: used.append(ls[0]['id'])
        here = nxt; enter(here, f); run()
    if pend: print(f'  ch{c}: bước chưa làm được theo đường kịch bản: {[s["id"] for s in pend]}')
    cnt = collections.Counter(seq)
    print(f'  ch{c}: vào >2 lần (thô): { {k: v for k, v in cnt.items() if v > 2} }')

print('== B. Người chơi tự do: chỉ bị ràng bởi needs/cửa trong map.json ==')
def playout(rng, strict):
    f = set(); here = M['meta']['start']; done = []; enter(here, f)
    while True:
        seen, g = closure(here, f)
        av = [s for s in ST if 'did:' + s['id'] not in f and all(n in f for n in s.get('needs', [])) and s['room'] in seen]
        if strict:
            nxt = next((s for s in ST if not s.get('optional') and 'did:' + s['id'] not in f), None)
            av = [s for s in av if s is nxt or (s.get('optional') and s['chapter'] <= (nxt['chapter'] if nxt else 9))]
        if not av: return f, done, here
        # đi lang thang vài bước rồi mới làm
        for _ in range(rng.randrange(0, 12)):
            o = list(nb(here, f))
            if o: here = rng.choice(o)[0]; enter(here, f)
        cand = [s for s in av if path(here, s['room'], f)]
        if not cand:
            return f, done, here
        s = rng.choice(cand); p, g = path(here, s['room'], f)
        f = set(g); here = s['room']; do(s, f); done.append(s['id'])
        if s['id'] == 'dawn': return f, done, here
for strict in (True, False):
    rng = random.Random(1); stuck = collections.Counter(); early = collections.Counter(); skipped = collections.Counter(); N = 250
    for i in range(N):
        f, done, here = playout(rng, strict)
        miss = [s['id'] for s in ST if not s.get('optional') and s['id'] not in done]
        if 'dawn' not in done: stuck[(here, miss[0] if miss else '-')] += 1
        for s in ST:
            if s['id'] in done:
                skipped.update(m for m in miss if ST.index(byid[m]) < ST.index(s) and s['id'] == 'dawn')
        hi = 0
        for d in done:
            c = byid[d]['chapter']
            if c < hi - 1: early[(d, c, hi)] += 1
            hi = max(hi, c)
    print(f' {"đúng thứ tự bắt buộc" if strict else "tự do theo needs"}: {N} lượt; kẹt: {dict(stuck.most_common(8))}')
    if not strict:
        print('  bước bắt buộc bị bỏ qua mà vẫn tới rạng đông:', dict(skipped.most_common(15)))

print('== C. Đường tắt theo từng bước khi đi bừa: phòng không có đường về mục tiêu ==')
f = set(); here = 'g_yard'; bad = []
for s in [x for x in ST if not x.get('optional')]:
    enter(here, f); seen, g = closure(here, f)
    for r in seen:
        for src in [r]:
            if not path(src, s['room'], f): bad.append((s['id'], r))
    p, g = path(here, s['room'], f); f = set(g); here = s['room']; do(s, f)
print('  ', bad[:20] or 'không có')

print('== D. Đóng Huyệt / vòng 5: bỏ qua dập nến, rải thuốc ==')
def portal(l):
    a, b = R[l['from']], R[l['to']]
    x0, x1 = max(a['x'], b['x']), min(a['x'] + a['width'], b['x'] + b['width'])
    z0, z1 = max(a['z'], b['z']), min(a['z'] + a['depth'], b['z'] + b['depth'])
    return ((x0 + x1) / 2, (z0 + z1) / 2)
def cen(r): r = R[r]; return (r['x'] + r['width'] / 2, r['z'] + r['depth'] / 2)
def dist(a, b, f):
    q = [(0, 0, a, cen(a))]; best = set(); n = 0
    while q:
        d, _, r, p = heapq.heappop(q)
        if r == 'END': return d
        if (r, p) in best: continue
        best.add((r, p))
        if r == b: n += 1; heapq.heappush(q, (d + math.dist(p, cen(b)), n, 'END', p))
        for x, l in nb(r, f):
            n += 1; heapq.heappush(q, (d + math.dist(p, portal(l)) + (4 if l['type'] in ('ladder','trapdoor','drop','rope','hatch') else 0), n, x, portal(l)))
    return float('inf')
f = set()
for s in ST:
    if s['id'] == 'out5': break
    do(s, f)
for l in L:
    if l['type'] == 'bolt': f.add('bolt:' + l['id'])
tot = 0; a = 'm_giua'
for b in ['m_huu', 'm_ta', 'm_dong', 'm_w', 'm_giua']:
    d = dist(a, b, f); tot += d; print(f'   {a}->{b} {d:.0f} m'); a = b
print(f'   tổng dập 5->1 + về rải thuốc: {tot:.0f} m')
a = 'm_giua'
for b in ['m_huu', 'm_ta', 'm_dong', 'm_w', 'm_giua']:
    p = path(a, b, f); print('  ', p[0] if p else None); a = b

print('== E. Cửa trong map không có trên đường đi kịch bản / changes ==')
for s in ST:
    if s.get('changes'): pass
allids = set(re.findall(r'\b[gmbau]_\w+', S))
print('   phòng map không được nhắc:', set(R) - allids, '| mã lạ:', allids - set(R))

MODE = '--theo-map' in sys.argv  # dùng khai báo changes của map thay vì danh sách reviewer
print('== F. Luật 4 trên đường đi kịch bản, chỉ tính đổi trạng thái mà kịch bản có tả ==')
# (bước -> phòng được reviewer xác nhận là kịch bản có tả thay đổi; chấm rộng tay)
SUP = {'lantern':['g_tank','g_yard'],'bamboo':['g_pomelo'],'lock':['g_hien','m_w'],'chest':['m_w'],'cord':['g_kyard'],
 'brake':['g_mill','g_tank','g_yard'],'pry':['b_w'],'rice':['m_w'],'ring1':['m_w','b_w','g_kyard'],
 'bellcord':['g_rear','g_dye'],'cloth':['a_dye'],'mirror':['m_dong'],'butterfly':['a_loft'],'box':['b_dong'],
 'visitor':['m_dong','m_w','b_w'],'charcoal':['u_kcellar'],'red':['u_rice','g_feast','g_alleyW'],'weave':['m_dong'],
 'ring2':['m_dong','g_alleyE','b_ta','g_dye'],'recipe':['b_ta'],'herb':['g_herb'],'fire':['m_w','m_ta'],'drawers':['m_ta'],
 'ring3':['m_ta','g_alleyE'],'tape4':['m_huu','g_back_e'],'tally':['g_servant'],'stands':['g_punish'],'screens':['m_huu'],
 'ring4':['m_huu','a_mai_giua'],'rope':['a_mai_tay','m_ta'],'key':['a_mai_giua'],'reflection':['g_yard'],
 'hatch':['m_giua','u_tomb','g_shrine'],'niche':['u_crypt'],'choice':['m_giua'],
 'ring5':['m_giua','m_huu','m_ta','m_dong','m_w'],'out5':['m_giua'],'out4':['m_huu'],'out3':['m_ta'],'out2':['m_dong'],'out1':['m_w'],'powder':['m_giua','g_yard']}
def story_routes():
    for p in parts:
        k = p[:2]
        if k not in ci: continue
        block = p.split('**Đường đi:**')[1].split('\n###')[0]
        segs = []
        for line in block.strip().split('\n'):
            ids = re.findall(r'[gmbau]_\w+', line)
            if ids: segs.append(('1906' if '1906:' in line else None, ids))
        yield ci[k], segs
here = 'g_yard'; f = set(); chw = 0
for c, segs in story_routes():
    pend = [s for s in ST if s['chapter'] == c]
    vis = {here: 1}; over = {}; era = None
    def run():
        while pend and pend[0]['room'] == here:
            s = pend.pop(0)
            for r in (s.get('changes', []) if MODE else SUP.get(s['id'], [])): vis.pop(r, None)
    run()
    for e, ids in segs:
        if e != era: vis = {}; era = e
        if ids[0] == here: ids = ids[1:]
        for x in ids:
            here = x; vis[x] = vis.get(x, 0) + 1
            if vis[x] > 2: over[x] = max(over.get(x, 0), vis[x])
            run()
    print(f'  ch{c}: {over or "đạt"}')

print('== G. Độ dài đoạn vòng 5 theo đúng đường kịch bản ==')
c5 = [s for c, s in story_routes() if c == 5][0]
seq = []
for _, ids in c5: seq += ids
i = seq.index('u_crypt')
i = seq.index('u_tomb', seq.index('b_giua'))   # xuống huyệt lần 2 = sau khi thắp vòng 5
tail = seq[i-1:seq.index('g_hien', i)]
p = cen(tail[0]); tot = 0
for a, b in zip(tail, tail[1:]):
    l = next(l for l in L if {l['from'], l['to']} == {a, b}); q = portal(l)
    tot += math.dist(p, q) + (4 if l['type'] in ('ladder','trapdoor','drop','rope','hatch') else 0); p = q
    if b in ('m_huu','m_ta','m_dong','m_w','m_giua'):
        tot += 2 * math.dist(p, cen(b))  # đi vào giữa phòng dập nến rồi quay ra
print('  ', tail, f'{tot:.0f} m')

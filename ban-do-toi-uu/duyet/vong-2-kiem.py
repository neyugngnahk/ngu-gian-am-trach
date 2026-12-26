#!/usr/bin/env python3
"""Kiểm độc lập vòng 2. Chạy: python vong-2-kiem.py   (không dùng check_map.py)"""
import json, re, math, heapq, sys, collections, os, itertools
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
M = json.load(open(D + '/map/map.json', encoding='utf-8'))
S = open(D + '/story/kich-ban.md', encoding='utf-8').read()
R = {r['id']: r for r in M['rooms']}; L = M['links']; ST = M['steps']; BY = {s['id']: s for s in ST}
VERT = ('ladder', 'trapdoor', 'drop', 'rope', 'hatch')

def ok(l, src, f):
    if l.get('oneway') and src != l['from']: return False
    if l.get('sealed_by') in f and l.get('unsealed_by') not in f: return False
    if src == l['to'] and l.get('up_sealed_by') in f and l.get('up_unsealed_by') not in f: return False
    if any(q not in f for q in l.get('requires', [])): return False
    return not (l['type'] == 'bolt' and 'bolt:' + l['id'] not in f and src != l['bolt_from'])
def bolts(r): return {'bolt:' + l['id'] for l in L if l['type'] == 'bolt' and l['bolt_from'] == r}
def eff(s): return set(s.get('gives', [])) | set(s.get('sets', [])) | {'did:' + s['id']}

def story_routes():
    for p in re.split(r'\n## (?=\d)', S):
        c = {'4.': 0, '5.': 1, '6.': 2, '7.': 3, '8.': 4, '9.': 5}.get(p[:2])
        if c is None: continue
        block = p.split('**Đường đi:**')[1].split('\n###')[0]
        segs = []
        for line in block.strip().split('\n'):
            warp = 'tỉnh lại ở' in line
            ids = re.findall(r'[gmbau]_\w+', line)
            if ids: segs.append(('1906' if '1906:' in line else None, ids, ids[-1] if warp else None))
        yield c, segs

def walk_story():
    print('== A/F. Đường kịch bản trên bản đồ; luật 4 tính trên đường đó ==')
    here = M['meta']['start']; f = set(bolts(here))
    for c, segs in story_routes():
        pend = [s for s in ST if s['chapter'] == c and (not s.get('optional'))]
        vis = {here: 1}; over = {}; era = None; used = set(); nodes = set(); lv = set(); short = []
        start = set(f)
        closed = {l['id'] for l in L if l.get('shortcut') and not (ok(l, l['from'], start) and (l['type'] != 'bolt' or 'bolt:' + l['id'] in start))}
        def run():
            while pend and pend[0]['room'] == here and all(n in f for n in pend[0].get('needs', []) if BY.get(n[4:], {}).get('optional') is None or not BY[n[4:]].get('optional')):
                s = pend.pop(0); f.update(eff(s))
                for r in s.get('changes', {}): vis.pop(r, None)
        # vật kết thúc tùy chọn: coi như người chơi có nhặt
        for s in ST:
            if s.get('ending') and s['chapter'] == c: pend.insert(next((i for i, t in enumerate(pend) if ST.index(t) > ST.index(s)), len(pend)), s)
        run()
        for e, ids, warp in segs:
            if e != era: vis = {here: 1}; era = e
            if ids[0] == here: ids = ids[1:]
            for x in ids:
                if x == warp:
                    here = x; vis[x] = vis.get(x, 0) + 1; f.update(bolts(x)); run(); continue
                ls = [l for l in L if {l['from'], l['to']} == {here, x} and ok(l, here, f)]
                if not ls: print(f'  ch{c}: KHÔNG đi được {here} -> {x}, trước bước {pend[0]["id"] if pend else "-"}')
                else:
                    used.add(ls[0]['id']); nodes |= {here, x}
                    if ls[0]['id'] in closed: short.append(ls[0]['id'])
                here = x; f.update(bolts(x)); lv.add(R[x]['level']); vis[x] = vis.get(x, 0) + 1
                if vis[x] > 2: over[x] = max(over.get(x, 0), vis[x])
                run()
        print(f'  ch{c}: quá 2 lần={over or "không"}; vòng={len(used)-len(nodes)+1}; đường tắt={sorted(set(short))}; tầng={sorted(lv)}; bước chưa làm={[s["id"] for s in pend]}')

def explore(links_patch=None, label=''):
    """duyệt hết trạng thái (phòng, bước đã làm, then đã mở)"""
    saved = [dict(l) for l in L]
    if links_patch:
        for l in L: l.update(links_patch.get(l['id'], {}))
    play = [s for s in ST if not s.get('optional') or s.get('ending')]
    bit = {s['id']: 1 << i for i, s in enumerate(play)}
    adj = collections.defaultdict(list)
    for l in L: adj[l['from']].append((l['to'], l)); adj[l['to']].append((l['from'], l))
    BL = {r: frozenset(bolts(r)) for r in R}
    cache = {}
    def fl(d):
        if d not in cache: cache[d] = frozenset().union(*[eff(s) for s in play if d & bit[s['id']]])
        return cache[d]
    s0 = (M['meta']['start'], 0, BL[M['meta']['start']]); idx = {s0: 0}; states = [s0]; back = [[]]; i = 0
    while i < len(states):
        r, d, b = states[i]; f = fl(d)
        nxt = [(x, d, b | BL[x]) for x, l in adj[r] if ok(l, r, f | b)]
        for s in play:
            if s['room'] == r and not d & bit[s['id']] and all(n in f for n in s.get('needs', [])):
                to = s.get('warp', r); nxt.append((to, d | bit[s['id']], b | BL[to]))
        for t in nxt:
            if t not in idx: idx[t] = len(states); states.append(t); back.append([])
            back[idx[t]].append(i)
        i += 1
    true_items = set(next(e for e in M['endings'] if e['id'] == 'nghich_tran')['requires'])
    good = {i for i, (r, d, b) in enumerate(states) if d & bit['dawn'] or (d & bit['choice'] and not true_items <= fl(d))}
    todo = list(good)
    while todo:
        for j in back[todo.pop()]:
            if j not in good: good.add(j); todo.append(j)
    dead = collections.Counter(states[i][0] for i in range(len(states)) if i not in good)
    print(f'  {label}: {len(states)} trạng thái; kẹt: {dict(dead.most_common(5)) or "không"}; rạng đông tới được: {any(d & bit["dawn"] for _, d, _ in states)}')
    for l, o in zip(L, saved): l.clear(); l.update(o)

def cen(r): r = R[r]; return (r['x'] + r['width'] / 2, r['z'] + r['depth'] / 2)
def portal(l):
    a, b = R[l['from']], R[l['to']]
    return ((max(a['x'], b['x']) + min(a['x'] + a['width'], b['x'] + b['width'])) / 2, (max(a['z'], b['z']) + min(a['z'] + a['depth'], b['z'] + b['depth'])) / 2)
def rule7():
    segs = [s for c, s in story_routes() if c == 5][0]
    seq = [x for _, ids, _ in segs for x in ids]
    i = seq.index('u_tomb', seq.index('b_giua')); tail = seq[i - 1:seq.index('g_hien', i)]
    p = cen(tail[0]); tot = 0
    for a, b in zip(tail, tail[1:]):
        l = next(l for l in L if {l['from'], l['to']} == {a, b}); q = portal(l)
        tot += math.dist(p, q) + (4 if l['type'] in VERT else 0); p = q
        if b in ('m_huu', 'm_ta', 'm_dong', 'm_w', 'm_giua'): tot += 2 * math.dist(p, cen(b))
    print(f'== Luật 7: đoạn vòng 5 theo đường kịch bản (chưa tính vòng tránh vật cản): {tot:.0f} m ==')

walk_story()
print('== B. Duyệt hết trạng thái ==')
explore(label='map hiện tại')
explore({'L28': {'sealed_by': 'did:screens'}}, 'đề xuất: L28 niêm từ bước screens tới powder_done') 
explore({'L28': {'sealed_by': 'did:screens', 'unsealed_by': 'ring4'}}, 'đề xuất: L28 niêm từ screens, mở khi vòng 4 cháy')
explore({'L28': {'sealed_by': 'did:screens'}, 'L39': {'sealed_by': 'did:visitor', 'unsealed_by': 'ring2'}}, 'đề xuất: L28 và thêm niêm L39 từ visitor tới ring2')
rule7()
cnt = collections.Counter(r['kind'] == 'corridor' for r in R.values())
print('Luật 1:', len(R), 'không gian,', cnt[True], 'hành lang')
must = {s['room'] for s in ST if not s.get('optional')}
print('Luật 2: phòng thiếu bước bắt buộc:', [r for r in R if R[r]['kind'] != 'corridor' and r not in must])
on = {x for _, segs in story_routes() for _, ids, _ in segs for x in ids}
print('Luật 3: không nằm trên đường kịch bản:', set(R) - on)
print('== Chữ còn lại trong map.json: đỏ / trường mô tả ==')
for r in M['rooms']:
    for k, v in r.items():
        if 'đỏ' in str(v): print('  đỏ:', r['id'], k, v if isinstance(v, str) else [x for x in v if 'đỏ' in str(x)])

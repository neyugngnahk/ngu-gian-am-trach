# -*- coding: utf-8 -*-
"""Dựng thiet-ke-can-nha-v3.docx từ ../map/map.json, ../map/*.png và noi_dung_khong_gian.py.

Chạy: python build.py   (chỉ dùng thư viện chuẩn). Trạng thái cửa tính bằng ../map/check_map.py.
"""
import contextlib, io, json, os, struct, sys, zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAP = os.path.join(ROOT, 'map')
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8')
sys.path[:0] = [HERE, MAP]
from noi_dung_khong_gian import ROOMS

buf = io.StringIO()
buf.reconfigure = lambda **k: None
with contextlib.redirect_stdout(buf):
    import check_map as C          # chạy toàn bộ phép kiểm bản đồ
if C.errors:
    sys.exit('check_map lỗi: ' + str(C.errors))

M = C.M
R, L, STEPS = C.R, M['links'], M['steps']
if set(R) != set(ROOMS):
    sys.exit(f'Mô tả lệch map.json: {sorted(set(R) ^ set(ROOMS))}')
# cùng cách đánh số với draw_map.py
NUM = {r['id']: i + 1 for i, r in enumerate(sorted(M['rooms'], key=lambda r: (r['level'], r['z'], r['x'])))}
CH = C.NAMES
LEVEL = {-1: 'tầng ngầm (-2,5 m)', 0: 'mặt đất', 1: 'gác, mái (+3,5 m)'}


def name(i):
    return f"{NUM[i]}. {R[i]['name']}"


def n(v):
    return f'{v:g}'.replace('.', ',')


# ------------------------------------------------------------------ OOXML
body, media, SRC = [], [], []
WIDTH = [9900]


def run(text, bold=False, size=None, color=None, italic=False):
    pr = ('<w:b/>' if bold else '') + ('<w:i/>' if italic else '')
    pr += f'<w:color w:val="{color}"/>' if color else ''
    pr += f'<w:sz w:val="{size}"/>' if size else ''
    return f'<w:r>{"<w:rPr>" + pr + "</w:rPr>" if pr else ""}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def P(text, style=None, **kw):
    st = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ''
    body.append(f'<w:p>{st}{run(text, **kw)}</w:p>')


def H1(t): P(t, 'Heading1')
def H2(t): P(t, 'Heading2')
def H3(t): P(t, 'Heading3')
def bullet(t): P('• ' + t)


def table(rows, widths, header=True, size=18, fills=None, first_bold=False):
    total = sum(widths)
    border = ''.join(f'<w:{s} w:val="single" w:sz="4" w:color="999999"/>'
                     for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    x = [f'<w:tbl><w:tblPr><w:tblW w:w="{total}" w:type="dxa"/><w:tblBorders>{border}</w:tblBorders>'
         '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/>'
         '</w:tblCellMar></w:tblPr><w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>']
    for i, row in enumerate(rows):
        head = header and i == 0
        x.append('<w:tr><w:trPr><w:cantSplit/>' + ('<w:tblHeader/>' if head else '') + '</w:trPr>')
        for j, (cell, w) in enumerate(zip(row, widths)):
            fill = 'EFE6D8' if head or (first_bold and j == 0) else (fills or {}).get((i, j))
            shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ''
            x.append(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}</w:tcPr>'
                     f'<w:p><w:pPr><w:spacing w:after="0"/></w:pPr>'
                     f'{run(str(cell), bold=head or (first_bold and j == 0), size=size)}</w:p></w:tc>')
        x.append('</w:tr>')
    x.append('</w:tbl>')
    body.append(''.join(x))
    body.append('<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>')


def image(fname, caption, max_w_cm, max_h_cm, folder=MAP):
    path = os.path.join(folder, fname)
    data = open(path, 'rb').read()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        sys.exit('Không phải PNG: ' + fname)
    w, h = struct.unpack('>II', data[16:24])
    k = min(max_w_cm * 360000 / w, max_h_cm * 360000 / h)
    cx, cy = int(w * k), int(h * k)
    media.append((fname, data))
    SRC.append(path)
    i = len(media)
    body.append(
        f'<w:p><w:pPr><w:keepNext/><w:jc w:val="center"/><w:spacing w:after="0"/></w:pPr><w:r><w:drawing>'
        f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{i}" name="{fname}" descr="{escape(caption)}"/><a:graphic>'
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>'
        f'<pic:nvPicPr><pic:cNvPr id="{i}" name="{fname}"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="img{i}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')
    body.append(f'<w:p><w:pPr><w:jc w:val="center"/></w:pPr>{run(caption, italic=True, size=18)}</w:p>')


def sect(a3):
    size = 'w:w="23811" w:h="16838" w:orient="landscape"' if a3 else 'w:w="11906" w:h="16838"'
    return (f'<w:sectPr><w:footerReference w:type="default" r:id="footer"/><w:pgSz {size}/>'
            '<w:pgMar w:top="1000" w:right="1000" w:bottom="1000" w:left="1000" w:footer="500"/></w:sectPr>')


def end_section(a3):
    body.append(f'<w:p><w:pPr>{sect(a3)}</w:pPr></w:p>')


def pagebreak():
    body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')


# ------------------------------------------------------------- chép mục từ kịch bản
STORY = open(os.path.join(ROOT, 'story', 'kich-ban.md'), encoding='utf-8').read().splitlines()


def story_section(key):
    """các dòng của mục kịch bản có tiêu đề chứa key (rỗng nếu chưa có)"""
    out, level = [], 0
    for line in STORY:
        h = len(line) - len(line.lstrip('#'))
        if level and 0 < h <= level:
            break
        if level:
            out.append(line)
        elif h and key.lower() in line.lower():
            level = h
    return out


def from_story(key, heading):
    lines = story_section(key)
    if not lines:
        return False
    H2(heading)
    P('Chép nguyên từ kịch bản; kịch bản là bản gốc.', italic=True, size=18)
    rows = []
    for line in lines + ['']:
        t = line.strip().replace('**', '').replace('`', '')
        if t.startswith('|'):
            cells = [c.strip() for c in t.strip('|').split('|')]
            if not all(set(c) <= set('-: ') for c in cells):
                rows.append(cells)
            continue
        if rows:
            k = max(map(len, rows))
            table([r + [''] * (k - len(r)) for r in rows], [9900 // k] * k, size=16)
            rows = []
        if t.startswith('#'):
            H3(t.lstrip('# '))
        elif t.startswith(('- ', '* ')):
            bullet(t[2:])
        elif t:
            P(t)
    return True


# ------------------------------------------------------------- cửa theo chương
TYPE = {'gate': 'Cổng ngõ', 'arch': 'Lối mở', 'door': 'Cửa', 'lock': 'Cửa khóa', 'bolt': 'Then một phía',
        'ladder': 'Thang', 'drop': 'Nhảy xuống', 'trapdoor': 'Cửa sập', 'hatch': 'Ván / cửa nhỏ',
        'beam': 'Xà trên mái', 'rope': 'Thang dây'}
FLAG = {'ring1': 'thắp vòng nến 1', 'ring2': 'thắp vòng nến 2', 'ring3': 'thắp vòng nến 3', 'ring4': 'thắp vòng nến 4',
        'ring5': 'thắp vòng nến 5', 'thiencan': 'giải khóa Thiên Can', 'bell': 'tháo dây chuông',
        'jail_key': 'có chìa Buồng Phạt', 'hatch_open': 'đã mở Huyệt', 'slab': 'kéo lẫy phiến đá',
        'rope_down': 'đã thả thang dây', 'powder_done': 'rải thuốc xong', 'did:brake': 'đã hãm cối',
        'did:red': 'sau khi vớt chỉ ở hầm', 'did:visitor': 'sau lời chú Khải', 'did:graves': 'sau khi thắp nhang ba mộ',
        'did:herbbook': 'khi đang ở Gác Thuốc', 'did:screens': 'sau khi ghép bóng chữ', 'did:box': 'khi mở hộp trang điểm',
        'did:out2': 'sau khi dập vòng 2', 'Đèn bão': 'khi nhặt đèn bão', 'Kìm': 'có kìm', 'Cuộn thừng': 'lấy cuộn thừng', 'Băng 4': 'khi lấy băng 4'}
fl_name = lambda f: FLAG.get(f, f)


def condition(l):
    c = []
    if l.get('lock'):
        c.append(l['lock'])
    if l.get('requires'):
        c.append('cần ' + ', '.join(map(fl_name, l['requires'])))
    if l['type'] == 'bolt':
        c.append(f"gỡ từ phía phòng {NUM[l['bolt_from']]}")
    if l.get('oneway'):
        c.append(f"một chiều {NUM[l['from']]} sang {NUM[l['to']]}")
    if l.get('sealed_by'):
        s = 'đóng lại: ' + fl_name(l['sealed_by'])
        if l.get('unsealed_by'):
            s += ', mở lại khi ' + fl_name(l['unsealed_by']).replace('sau khi ', '')
        c.append(s)
    if l.get('note'):
        c.append(l['note'])
    return '; '.join(c)


changing = [l for l in L if condition(l)]
free = [l for l in L if not condition(l)]

legs = C.legs_all
snap = {c: [] for c in range(6)}
seen_in = {r: set() for r in R}
for s, _, path, flags in legs:
    ch = s['chapter']
    snap[ch] += [flags, flags | C.effects(s)]
    for r in path + [s['room']]:
        seen_in[r].add(ch)


def is_open(l, fl):
    if l['type'] == 'bolt' and 'bolt:' + l['id'] not in fl:
        return False
    return C.passable(l, l['from'], fl) or (not l.get('oneway') and C.passable(l, l['to'], fl))


def state(l, ch):
    seq = [is_open(l, f) for f in snap[ch]]
    a, z = seq[0], seq[-1]
    if all(seq):
        return 'Mở'
    if not any(seq):
        return 'Đóng'
    if a and not z:
        return 'Mở rồi đóng'
    if z and not a:
        return 'Mở ra'
    return 'Đổi trong chương'


# ------------------------------------------------------------- điểm lưu
PUZZLE = {'lock': 'Khóa Thiên Can', 'pry': 'Nắp chum', 'rice': 'Năm bát gạo', 'weave': 'Khung cửi', 'herb': 'Sinh địa',
          'weigh': 'Toa Ngũ Vị', 'screens': 'Bóng bình phong', 'hatch': 'Bốn chốt', 'tablet': 'Gõ trả lời'}
step_room = {s['id']: s['room'] for s in STEPS}
step_ch = {s['id']: s['chapter'] for s in STEPS}
order = [s['id'] for s in STEPS]
SAVES = {}
for k, s in enumerate(STEPS):
    why = []
    if k == 0 or STEPS[k - 1]['chapter'] != s['chapter']:
        why.append(f"vào {CH[s['chapter']]}")
    if s['id'] in PUZZLE:
        why.append(f"giải xong câu đố {PUZZLE[s['id']]}")
    if s['id'].startswith(('ring', 'out')):
        why.append(('thắp' if s['id'].startswith('ring') else 'dập') + ' xong vòng ' + s['id'][-1])
    if why:
        SAVES.setdefault(s['room'], []).extend(why)
# trước mỗi đoạn đuổi: lưu ở phòng của việc liền trước (nơi hồi sinh)
RESPAWN = []
for c in M['chases']:
    k = order.index(c['step'])
    room = STEPS[k - 1]['room']
    RESPAWN.append((c, room))
    SAVES.setdefault(room, []).append('trước đoạn đuổi ' + c['name'])
SAVES.setdefault(step_room['hatch'], []).append('trước khi mở Huyệt (ô riêng, không ghi đè)')


# ------------------------------------------------------------------ nội dung
levels = {v: [r for r in M['rooms'] if r['level'] == v] for v in (0, 1, -1)}
area = {v: sum(r['width'] * r['depth'] for r in rs) for v, rs in levels.items()}
total = sum(area.values())
blocked = sum(r.get('blocked_m2', 0) for r in M['rooms'])
corr = sum(r['kind'] == 'corridor' for r in M['rooms'])

P('NGŨ GIAN ÂM TRẠCH: Thiết kế căn nhà (bản 3, 39 không gian)', 'Title')
P('Bản vẽ và mô tả để người dựng cảnh và họa sĩ làm theo. Vẫn là ngôi nhà ấy, gọn lại còn 39 chỗ: chỗ nào người chơi '
  'cũng phải tới và phần lớn có việc để làm. Kích thước, cửa, khóa lấy từ bản đồ cuối (map.json); truyện theo kịch bản '
  'bản 5. Mô tả mỹ thuật và chỗ đặt đồ vật là đề xuất, chưa ai chơi thử.')
H2('Đọc tài liệu này thế nào')
for t in ['Mục 1 đến 3: nhìn tổng thể, cách không bị lạc, giải nghĩa từ khó.',
          'Mục 4 và 5: mặt bằng ba tầng và đường đi từng chương (hình khổ lớn).',
          'Mục 6 đến 9: vật liệu, màu, ánh sáng, nhân vật.',
          'Mục 10: từng không gian một. Mục 11 và 12: cửa mở theo chương, kẻ săn.',
          'Mục 13 và 14: điểm lưu, việc còn bỏ ngỏ.',
          'Phụ lục cuối (dành cho người dựng game, có từ kỹ thuật): bảng cửa, hiệu năng, phòng lỗi. Đọc truyện thì bỏ qua được.']:
    bullet(t)

H1('1. Căn nhà là gì')
P('Căn nhà là một nhân vật không biết nói: một cái máy dựng lên để giữ một người dưới đất, cứ 30 năm lại đòi một người '
  'nữa. Muốn đi tiếp phải thắp nến; mỗi vòng nến mở thêm đường, và cũng mở thêm một chốt cho thứ nằm dưới Cột Trấn.')
table([['Lúc', 'Người chơi thấy', 'Sự thật'],
       ['Mới vào', 'Nhà thờ họ cũ, thắp nến cho tổ tiên', 'Năm gian là năm chốt của một cái khóa'],
       ['Giữa game', 'Nhà đang “thức”: cửa đóng, đường đổi', 'Mỗi vòng nến mở một chốt'],
       ['Cuối game', 'Nhà siết lại quanh Cột Trấn, cửa sập cả', 'Phải trả đúng tên cho người bị chôn']],
      [1900, 4000, 4000])
P('Cảm giác cần giữ: đẹp trước, sợ sau (nhà từng ấm rồi bị bỏ); bị quan sát (khe vách, khe sàn gác); bị nhốt (then, xích); '
  'lặp lại (đồ vật giống nhau giữa 1906, 1996 và 2026).')
table([['Hạng mục', 'Thông số'],
       ['Hướng', 'Mặt nhà quay về Nam. Trên mặt bằng, phía Bắc ở trên.'],
       ['Số không gian', f"{len(R)} ({len(R) - corr} phòng, sân, gác; {corr} hiên và ngõ): mặt đất {len(levels[0])}, gác và mái {len(levels[1])}, ngầm {len(levels[-1])}"],
       ['Diện tích sàn', f"mặt đất {n(area[0])} m², gác {n(area[1])} m², ngầm {n(area[-1])} m², tổng {n(total)} m²"],
       ['Trừ đồ chắn', f"còn khoảng {total - blocked:.0f} m² đi được (ước tính)"],
       ['Thời lượng', 'Khoảng 5 đến 6 giờ lần chơi đầu (ước tính trên giấy)'],
       ['Cao độ', 'Sàn 0,0 · gác +3,5 · đỉnh nóc +5,2 · hầm -2,5 (đề xuất)'],
       ['Cửa, cột', 'Cửa cao 1,9 m, ngưỡng gỗ 25 cm; cột cái 35 cm, Cột Trấn 45 cm (đề xuất)']],
      [2200, 7700], first_bold=True)

H1('2. Đi đường và không bị lạc')
P('Đường đi ngoằn ngoèo nhưng luôn đọc được. Người chơi chỉ cần nhớ 5 khu, mỗi khu có một thứ để nhìn và một thứ để nghe.')
image('ban-do-trong-dau.png', 'Hình 1. Bản đồ trong đầu: 5 khu', 17, 11)
table([['Khu', 'Hình nhớ', 'Mốc cao nhìn từ xa', 'Âm thanh'],
       ['Trước (sân, ao, vườn bưởi)', 'Cái cổng', 'Hàng cau cao bên bể nước', 'Xích cổng va nhau'],
       ['Lõi năm gian (gian, hiên, buồng)', 'Mái nhà nhiều cột', 'Nóc mái Gian Thờ', 'Cột gõ ba tiếng'],
       ['Sau (ngõ hậu, sân sau, vườn thuốc, mộ)', 'Cây đa', 'Cây đa cụt', 'Chuông nhỏ trên cây'],
       ['Tây (sân bếp, vại, nhà xay, Ngõ Tây)', 'Cái kho', 'Mái Gác Kho Thóc', 'Cối xay tự quay'],
       ['Đông (Nhà Nhuộm, gia nhân, Ngõ Đông)', 'Sào vải', 'Sào vải chàm trên Gác Phơi', 'Sào tre va nhau lách cách']],
      [3300, 1700, 2600, 2300], first_bold=True)
for t in ['Sân Giếng: lúc rạng đông, dưới đống ngói đã dạt lộ bậc cổng khắc ba năm 1936, 1966, 1996.',
          'Không có bản đồ cho sẵn: Minh có sổ tay, đi qua phòng nào tự vẽ phòng đó kèm hình nhớ của khu.',
          'Cửa đóng thì luôn thấy lý do: then sập, giàn đổ, dây buộc, ngói sụp.',
          'Đường tắt: then gỡ từ một phía rồi đi được hai chiều. Lỗ trút thóc và nắp hầm chỉ đi một chiều.',
          'Ngõ Đông và Ngõ Tây rộng 3 m, rào hoặc gạch đổ so le để che tầm nhìn; hai ngõ hậu có máng đổ, chum vỡ, giàn củi.',
          'Đèn ấm chỉ đặt ở chỗ đáng tới; hành lang để tối để mốc sáng dẫn đường.',
          'Nhịp gõ “ba nhanh một chậm” theo suốt game và là lời giải dưới huyệt.',
          'Nếu chơi thử có người lạc quá 5 phút mà không biết cần tìm gì thì sửa bản đồ.']:
    bullet(t)
table([['Số', 'Không gian', 'Mốc nhận diện', 'Rộng × sâu (m)', 'Tầng']] +
      [[NUM[i], R[i]['name'], R[i]['landmark'], f"{n(R[i]['width'])} × {n(R[i]['depth'])}",
        {0: 'đất', 1: 'gác', -1: 'ngầm'}[R[i]['level']]] for i in sorted(R, key=NUM.get)],
      [600, 2900, 3900, 1500, 1000], size=16)

H1('3. Từ cần biết')
table([['Từ', 'Nghĩa dễ hiểu']] + [list(x) for x in [
    ('Gian, chái', 'Một khoang của nhà cổ; chái là khoang đầu hồi hai bên.'),
    ('Hiên', 'Lối có mái chạy trước mặt nhà.'),
    ('Hậu Tẩm, Từ Đường, Huyết Huyệt', 'Buồng kín sau bàn thờ; nhà thờ họ; hố chôn người dưới cột.'),
    ('Hương án, bài vị, gia phả', 'Bàn đặt đồ cúng; tấm gỗ ghi tên người khuất; sổ các đời trong họ.'),
    ('Then, đường tắt', 'Chốt cài một phía; mở xong thì đi được hai chiều.'),
    ('Mốc nhận diện', 'Vật dễ nhớ để biết mình đang đứng đâu.'),
    ('Vật cản, vật che', 'Đồ đặt trong phòng để đường không thẳng và có chỗ khuất.'),
    ('Chỗ nấp', 'Nơi người chơi chui vào để kẻ săn không thấy.'),
    ('Cảnh lớn (set piece)', 'Đoạn dàn dựng đặc biệt, người chơi nhớ lâu.'),
    ('Greybox (dựng khối thô)', 'Dựng nhà bằng khối đơn giản để đi thử trước khi làm đẹp.'),
    ('Mảnh dùng lại (modular)', 'Một mảnh tường, cửa, cột làm một lần rồi ghép nhiều nơi.'),
    ('Lý trí', 'Thanh đo độ tỉnh táo của Minh; tối và ma làm tụt, đèn làm hồi.'),
]], [3000, 6900], first_bold=True)
end_section(False)

H1('4. Mặt bằng ba tầng')
P('Số trên hình trùng với số phòng ở mục 2, 10 và 11. Kích thước theo mét.')
image('mat-bang-de-doc.png', 'Mặt đất, bản dễ đọc (số phòng, tên, cửa)', 34, 22)
pagebreak()
for i, (f, c) in enumerate([('mat-bang-tang-0.png', 'Mặt đất'), ('mat-bang-tang-gac.png', 'Gác và mái'),
                            ('mat-bang-tang-ham.png', 'Tầng ngầm')], 2):
    if i > 2:
        pagebreak()
    image(f, f'Hình {i}. {c}', 39, 24)
pagebreak()
H1('5. Đường đi theo chương')
for ch in range(6):
    if ch:
        pagebreak()
    H2(CH[ch])
    image(f'lo-trinh-chuong-{ch}.png', f'Hình {5 + ch}. Lộ trình {CH[ch]}', 39, 22)
end_section(True)

H1('6. Kết cấu và vật liệu chung')
table([['Bộ phận', 'Mô tả', 'Nay (2026)', 'Ký ức 1906'],
       ['Mái', 'Ngói mũi hài, rui mè tre', 'Ngói vỡ, trăng lọt thành vệt, dột', 'Ngói kín, khói đèn ám vàng'],
       ['Khung', 'Gỗ lim, vì kèo, chạm lá lật', 'Mối, nứt, rỉ nhựa sẫm', 'Gỗ mới, vết đục rõ'],
       ['Vách', 'Ván gỗ; tường hậu gạch trát vôi', 'Vôi bong, mốc, vết cào', 'Vôi trắng ngà'],
       ['Nền trong nhà', 'Gạch Bát Tràng đỏ 30 cm', 'Rêu, gạch vỡ kêu', 'Gạch lau bóng'],
       ['Cửa', 'Cửa bức bàn mặt trước, cửa ván giữa các phòng', 'Bản lề rít, then mục', 'Then chắc, giấy đỏ dán'],
       ['Tường bao, ngõ', 'Gạch trần, mái ngói che đầu tường', 'Rêu chân tường, sụt mảng', 'Vôi mới, ngõ sạch'],
       ['Sân, vườn', 'Gạch nghiêng, đất nện, ao', 'Cỏ mọc khe, lá mục', 'Gọn, có người làm'],
       ['Nhà phụ', 'Cột tre, phên nứa, mái rạ', 'Mái sập một phần', 'Lành, đầy đồ nghề'],
       ['Hầm', 'Vòm gạch thấp, đất nện, vì chống', 'Nước rịn, rễ xuyên trần', 'Khô, có kệ và đèn']],
      [1700, 2900, 2800, 2500], first_bold=True)
H2('Mảnh dùng lại')
P('Làm ít mảnh, ghép nhiều lần; nơi này khác nơi kia nhờ đồ vật, ánh sáng và mốc nhận diện.')
table([['Bộ', 'Gồm', 'Biến thể', 'Dùng ở'],
       ['Một kiểu buồng', 'Cột, vì kèo, vách 1 m và 2 m', 'lành, thủng, cào, có khe nhìn', 'Năm gian, buồng, nhà phụ'],
       ['Một kiểu cửa then', 'Cánh, khung, then', 'mở, cài, niêm, sập', 'Mọi lối'],
       ['Một kiểu ngõ', 'Đoạn tường 2 m, góc, cổng cuốn', 'đổi vật che', 'Sáu hiên và ngõ'],
       ['Một bộ sân', 'Gạch, cây, chum, giàn', 'đứng, đổ, vỡ', 'Sân và vườn'],
       ['Đường trên cao và ngầm', 'Thang, xà 25 cm, ván, vì chống', 'lành, mục, gãy', 'Gác, mái, hầm']],
      [2200, 2900, 2400, 2400], first_bold=True)

H1('7. Bảng màu')
colors = [('Gỗ lim cổ', '2F2117', 'Khung, vách, cửa'), ('Gỗ lim tối', '1A110C', 'Cột Trấn, quan tài'),
          ('Ngói mũi hài', '5E3A2B', 'Mái'), ('Tường vôi cũ', '8E8879', 'Vách, tường bao'),
          ('Rêu mốc ẩm', '4E5645', 'Chân tường, sân, ao'), ('Gạch Bát Tràng', '6A3528', 'Nền'),
          ('Sơn son bong', '7C251C', 'Đồ thờ'), ('Thếp vàng cũ', 'B48D3C', 'Hoành phi, hương án'),
          ('Đồng lên ten', '5B644B', 'Hạc, chân nến'), ('Trăng lạnh', '7F95AB', 'Ánh ngoài trời'),
          ('Đêm mưa', '2A3642', 'Bóng tối ngoài trời'), ('Đèn dầu / nến', 'E0903E', 'Đèn bão, nến'),
          ('Đèn dầu lạc 1906', 'E69C44', 'Ký ức'), ('Huyết dụ (độc quyền)', '4E0F2E', 'Chỉ trên áo của Quỷ Trùng')]
table([['Tên', 'Mã màu', 'Mẫu', 'Dùng cho']] + [[a, '#' + b, '', c] for a, b, c in colors],
      [2600, 1400, 1200, 4700], fills={(i + 1, 2): c[1] for i, c in enumerate(colors)})
P('Màu huyết dụ (tím đỏ sẫm, ngả tím rõ) không dùng cho bất cứ thứ gì khác: người chơi thấy nó là biết phải sợ.')

H1('8. Ánh sáng và âm thanh chung')
table([['Vùng', 'Nguồn sáng', 'Ý đồ'],
       ['Sân, vườn, ngõ', 'Trăng bạc, mưa phùn', 'Lạnh, thoáng mà không lối ra'],
       ['Năm gian', 'Than, đèn thờ, đèn bão, nến', 'Ấm từng chỗ giữa nền tối'],
       ['Buồng trong', 'Khe vách, một đèn', 'Kín, bị theo dõi'],
       ['Gác và mái', 'Vệt trăng qua ngói vỡ', 'Đánh dấu chỗ đặt chân'],
       ['Tầng ngầm', 'Chỉ đèn người chơi', 'Mất phương hướng'],
       ['Ký ức 1906', 'Đèn dầu lạc ấm, ngói kín', 'Nhận ra ngay là quá khứ']],
      [2900, 3200, 3800], first_bold=True)
P('Sương ẩm và khói hương mỏng, hạt phim rất nhẹ. Từ Mở đầu, mỗi lần người chơi gõ vào đâu thì nhà đáp lại.')

H2('Số để dựng ánh sáng')
table([['Nguồn', 'Màu (nhiệt độ màu)', 'Tầm chiếu', 'Ghi chú'],
       ['Đèn bão của Minh', 'ấm, khoảng 2000 K', '6 m, rõ nhất trong 3 m', 'Một trong hai đèn được đổ bóng'],
       ['Một cụm nến', 'ấm, khoảng 1900 K', '3 m', 'Không đổ bóng; chập chờn nhẹ'],
       ['Đèn dầu lạc 1906', 'ấm vàng, khoảng 2200 K', '5 m', 'Chỉ trong ký ức'],
       ['Trăng', 'lạnh, khoảng 7000 K', 'toàn sân', 'Một nguồn hướng; bóng ngoài trời tính sẵn'],
       ['Nền tối nhất', 'ngả xanh', 'mọi nơi', 'Vẫn thấy mép cửa và bậc: đen nhất không dưới 3% độ sáng']],
      [2300, 2100, 1900, 3600], first_bold=True)
table([['Khung hình mẫu', 'Đứng ở đâu, thấy gì', 'Màu chủ'],
       ['Khu Trước', 'Sau cổng nhìn Bắc: giếng giữa khung, mái Gian Thờ đen trên trời, tàn hương đỏ', 'Trăng lạnh'],
       ['Lõi năm gian', 'Cửa Chái Tây nhìn vào: than hồng thấp, cột cắt khung, góc trong tối hẳn', 'Cam than trên gỗ lim'],
       ['Khu Sau', 'Giữa Sân Sau: đa cụt ngược sáng, chuông bạc lóe một điểm', 'Xanh bạc'],
       ['Khu Tây', 'Giữa hai dãy vại nhìn khe vách: một vệt đèn ngang mặt', 'Rêu và một vệt ấm'],
       ['Khu Đông', 'Gác Phơi: bốn lớp vải chàm, bóng hai người, đèn thấp', 'Chàm']],
      [1900, 5900, 2100], first_bold=True)
H2('Khung hình phác')
P('Tranh phác bố cục, mảng sáng tối và màu chủ; không phải hình cuối.')
import ve_khung_hinh
for k, (fname, cap) in enumerate(ve_khung_hinh.ve(), 1):
    image(fname, f'Khung {k}. {cap}', 16, 11, folder=ve_khung_hinh.OUT)
P('Luật màu: không đèn ấm nào được làm sơn son trông giống huyết dụ. Đồ sơn son để thô ráp, lộ vệt cam và thếp vàng; '
  'huyết dụ luôn ngả tím, hơi bóng ướt và tự sáng rất nhẹ để giữ sắc tím dưới ánh cam. Kiểm: chụp cạnh nhau dưới đèn '
  'bão ở 2 m và 6 m, 5 người đều phải chỉ đúng.')
from_story('Âm thanh', 'Kế hoạch âm thanh')

H1('9. Tạo hình nhân vật')
P('Chiều cao và hình khối theo hồ sơ concept đã có; mã màu, chuyển động, tầm thấy rõ là đề xuất. Tô đen toàn thân vẫn '
  'phải nhận ra từng người.')
CHARS = [
 ('Minh (người chơi)', '1,72 m', 'Chữ nhật đứng, vai khum, túi lệch hông', 'Gió xanh rêu, thun xám, kaki', '4F5B45', 'Chỉ thấy tay, bóng, phản chiếu; chạm đồ dè dặt', 'Tay luôn trong khung'),
 ('Chú Khải', '1,70 m', 'Khối vuông, lưng còng, cổ cài kín', 'Sơ mi trắng, áo the đen, dép da', '17161A', 'Đứng quá thẳng, đi chậm, xoay chùm chìa', 'Đèn pin thấy từ 15 m, mặt từ 4 m'),
 ('Bóng bố (Hưng)', '1,73 m', 'Khung giống Minh, nghiêng vì chân trái', 'Sơ mi kẻ xanh nhạt, kaki', '8FA9BF', 'Lết chân, chống tay; không nhìn thẳng', 'Nhòe từ xa; mặt chỉ rõ ở kết thật'),
 ('Thảo', '1,22 m', 'Tròn, nhỏ, ngồi co chân', 'Áo vàng nhạt, khăn thêu che gáy, vòng chuông', 'D9C27A', 'Ngồi, ngủ; không cảnh nguy hiểm', 'Qua ảnh và điện thoại'),
 ('Cụ Tước', '1,68 m', 'Tam giác đáy rộng, râu ba chòm', 'Áo the thâm, khăn xếp, gậy mun', '2B2430', 'Chậm, gõ gậy; một lần cúi đầu', '2 đến 5 m trong ký ức'),
 ('Lụa (oán hồn)', '1,58 m', 'Giọt dài: tóc và váy đổ xuống đất', 'Yếm ngà, quần lĩnh đen, chân trần', 'CFC6B4', 'Chỉ nhích khi không bị nhìn; treo lơ lửng', 'Chân thấy trước; mặt chỉ trong 1 m'),
 ('Mận', '1,50 m', 'Nhỏ, nép sát vách', 'Áo nâu vá vai, chân đất, trâm gỗ', '7A5A3C', 'Rón rén, ôm vật trước ngực', 'Chủ yếu thấy bàn tay'),
 ('Lão Quản Gia', '1,62 m', 'Thấp đậm, chân vòng kiềng, đèn lồng chìa ra', 'Áo nâu sẫm, guốc mộc, một mắt sụp', '4A3524', 'Giơ đèn ngang mặt, nghiêng tai phải', 'Đèn lồng thấy từ 12 m'),
 ('Thầy Bảy', '1,78 m', 'Cột cao gầy, đầu trọc', 'Áo tràng nâu xám, dây ngũ sắc thiếu đỏ', '6E665A', 'Đi đều theo tiếng tụng; dừng là đang nghe', 'Bóng rõ từ 10 m'),
 ('Ông Đồ Cẩn', '1,65 m', 'Đường thẳng đứng, râu dài, hòm thuốc', 'Áo dài chàm bạc, kính tròn', '33465A', 'Bắt mạch ba ngón; hồn chỉ đường bằng mắt', '1 đến 4 m; không cận vết khâu'),
 ('Cậu Tín', '1,70 m', 'Mảnh, vai lệch, chân co', 'Áo vải mộc rộng của anh', 'A89F8C', 'Ho vào tay áo, khắc bằng tay trái', 'Trong ký ức, 2 đến 5 m'),
 ('Hào (người)', '1,71 m', 'Thẳng, đầy, cằm hếch, móng út dài', 'Lụa lam đậm, nhẫn ngọc', '1F3A4A', 'Gõ móng lên bàn, cười mỉa', 'Trong ký ức, 2 đến 5 m'),
 ('Quỷ Trùng', '2,30 m', 'Gù chạm xà, tay dài quá gối, rễ tỏa từ ngực', 'Áo huyết dụ mục, da xám bùn, móng, xích', '4E0F2E', 'Nghiêng, khựng, rồi lao; kéo xích', 'Xem bảng dưới')]
table([['Nhân vật', 'Cao', 'Dáng bóng', 'Trang phục', 'Màu', 'Chuyển động', 'Thấy rõ']] +
      [list(c[:4]) + ['#' + c[4], c[5], c[6]] for c in CHARS],
      [1400, 650, 1850, 1800, 950, 1800, 1450], size=15, first_bold=True,
      fills={(i + 1, 4): c[4] for i, c in enumerate(CHARS) if c[4] in ('CFC6B4', 'D9C27A', '8FA9BF', 'A89F8C')})
table([['Chương', 'Quỷ Trùng được thấy đến đâu'],
       ['Mở đầu, 2', 'Không thấy; chỉ tiếng gõ'],
       ['1', 'Chỉ một vạt áo trong ký ức'],
       ['3', 'Móng tay phải của Hào khi còn sống'],
       ['4', 'Trước vòng 4 chỉ rễ có móng qua kẽ; sau vòng 4 thấy lưng áo và các khớp bò dưới trần'],
       ['5', 'Trước vòng 5 chỉ báo hiệu; sau vòng 5 đứng thẳng, thấy trọn thân và mặt một lần, lúc nghe tên mình']],
      [1900, 8000], first_bold=True)
from_story('làm được gì', 'Minh làm được gì và không làm được gì')

H2('Sổ tay, phụ đề, menu')
P('Sổ tay: trang giấy dó ngả vàng, nét bút chì tự vẽ phòng và vật phụ của vòng nến; bốn thẻ: bản đồ, đồ vật, chữ đã đọc, gợi ý. '
  'Phụ đề: chữ trắng ngà trên nền đen mờ, cỡ chỉnh được, có tên người nói và hướng tiếng. Menu: chữ trên nền sân giếng tối, '
  'không nhạc; có Gỡ kẹt, hai mức chơi, mức đồ họa, giữ phím hoặc bấm một lần. Lý trí không có thanh số: Lung lay thì mép '
  'màn hình tối và hạt phim dày lên; Sắp vỡ thì màu nhạt đi, mép hình thở theo nhịp tim, chữ trong sổ tay run.')
import ve_khung_hinh
image(*ve_khung_hinh.ui(), 16, 10, folder=ve_khung_hinh.OUT)

H1('10. Từng không gian')
ZONES = [('san', 'Khu Trước'), ('nha', 'Năm gian và hiên'), ('buong', 'Buồng trong'), ('hau', 'Ngõ hậu'),
         ('bac', 'Khu Sau (phía bắc)'), ('dong', 'Khu Đông'), ('tay', 'Khu Tây'), ('gac', 'Gác'), ('mai', 'Gác mái'), ('ham', 'Tầng ngầm')]
assert {r['zone'] for r in M['rooms']} <= {z for z, _ in ZONES}
HIDE = {}
for h in M['hiding_spots']:
    HIDE.setdefault(h['room'], []).append(h['spot'])
for z, label in ZONES:
    rs = sorted((r for r in M['rooms'] if r['zone'] == z), key=lambda r: NUM[r['id']])
    if not rs:
        continue
    H2(label)
    for r in rs:
        i, d = r['id'], ROOMS[r['id']]
        H3(name(i))
        exits = []
        for l in L:
            for a, b in ((l['from'], l['to']), (l['to'], l['from'])):
                if a == i and not (l.get('oneway') and a != l['from']):
                    exits.append(f"{name(b)} ({TYPE[l['type']].lower()})")
        used = ', '.join(CH[c] for c in sorted(seen_in[i])) or 'chỉ khi đi vòng tùy ý'
        rows = [['Kích thước', f"{n(r['width'])} × {n(r['depth'])} m ({n(r['width'] * r['depth'])} m²) · {LEVEL[r['level']]}"],
                ['Để làm gì', r['purpose']], ['Mốc nhận diện', r['landmark']],
                ['Khí chất', d['mood']], ['Ánh sáng', d['light']], ['Âm thanh', d['sound']],
                ['Lối đi sang', ' · '.join(exits)],
                ['Chỗ nấp', ', '.join(HIDE[i]) + '.' if i in HIDE else 'Không có (lối đi trống trải).'],
                ['Người chơi đi qua ở', used]]
        if r.get('blockers'):
            rows.append(['Đồ chắn đường', ', '.join(dict.fromkeys(b['label'] for b in r['blockers']))])
        acts = [f"{CH[s['chapter']]}: {s['action']}" + (' (tùy chọn)' if s.get('optional') else '')
                + (f" (được: {', '.join(s['gives'])})" if s.get('gives') else '') for s in STEPS if s['room'] == i]
        rows.append(['Việc phải làm', ' · '.join(acts) if acts else r.get('role', 'Đi qua.')])
        rows.append(['Cốt truyện', r['story']])
        if i in SAVES:
            rows.append(['Điểm lưu', 'Tự lưu: ' + '; '.join(SAVES[i]) + '.'])
        rows.append(['Đổi theo chương', ' · '.join(f'{CH[k]}: {v}' for k, v in sorted(d['changes'].items())) or 'Không đổi.'])
        table(rows, [2000, 7900], header=False, first_bold=True)
        table([['Đồ vật', 'Chỗ đặt', 'Để làm gì']] + [list(o) for o in d['objs']], [3700, 2200, 4000])
end_section(False)

H1('11. Cửa và khóa theo chương')
P('“Mở”: đi được suốt chương. “Mở ra”: đầu chương còn đóng, trong chương mở. “Mở rồi đóng”: ngược lại. '
  '“Đóng”: cả chương không qua được. “Đổi trong chương”: đóng mở hơn một lần. Tính theo đường chơi đúng thứ tự, '
  'nhặt đủ đồ tùy chọn. Then một phía chỉ tính là mở sau khi người chơi đã gỡ. Thang gian Thờ xuống Huyệt gãy: '
  'chỉ đi xuống được cho tới khi thắp vòng 5.')
table([['Chương', 'Cửa nào mở, cửa nào đóng (nói thường)'],
       ['Mở đầu', 'Giàn mướp đổ chặn lối về; mở cổng tre bờ ao; giải Thiên Can để vào bếp.'],
       ['1', 'Gỡ then từ Nhà Xay làm đường tắt; thang gác kho đổ; thắp vòng 1 thì ngõ và cửa sau Buồng Thóc mở.'],
       ['2', 'Nắp gác và cửa buồng cưới sập, chú Khải cài chốt; thắp vòng 2 mở lại, thông Ngõ Đông.'],
       ['3', 'Giàn đổ bít lối Vườn Thuốc; then ra Ngõ Đông sập; vòng 3 mở khu gia nhân, Hậu Tẩm, Hiên Đông.'],
       ['4', 'Cửa sau Gian Hữu sập khi lấy băng 4; vòng 4 hạ thang lên mái; thang dây thành đường tắt.'],
       ['5', 'Mở Trung Đường và Huyệt; vòng 5 sập mọi cửa gian; rải thuốc thì mở lại.']], [1300, 8600], first_bold=True)
P('Bảng từng cửa (kèm mã) nằm ở Phụ lục A cuối tài liệu, dành cho người dựng game.')
body_before_appendix = len(body)
rows = [['Mã', 'Từ', 'Đến', 'Loại', 'Điều kiện'] + CH]
for l in sorted(changing, key=lambda l: l['id']):
    rows.append([l['id'], name(l['from']), name(l['to']), TYPE[l['type']], condition(l)] + [state(l, c) for c in range(6)])
COL = {'Mở': 'E2EFD9', 'Đóng': 'F4DDD8'}
fills = {(i, j): COL.get(v, 'FCF0C8') for i, row in enumerate(rows) if i for j, v in enumerate(row) if j >= 5}
table(rows, [700, 3000, 3000, 1500, 5700] + [1250] * 6, size=16, fills=fills)
H2('Lối luôn mở')
table([['Mã', 'Từ', 'Đến', 'Loại']] + [[l['id'], name(l['from']), name(l['to']), TYPE[l['type']]] for l in free],
      [900, 6200, 6200, 3000], size=16)
appendix = body[body_before_appendix:]
del body[body_before_appendix:]
end_section(True)

H1('12. Kẻ săn và chỗ rượt đuổi')
P('Lão Quản Gia và Thầy Bảy chỉ có trong ký ức 1906. Cả năm kẻ đuổi dùng chung một nền: tự tìm đường, '
  'nghe tiếng, thấy thì đuổi, mất dấu thì quay về, bắt được thì tải lại; mỗi kẻ có cách nghĩ riêng (xem kịch bản).')
table([['Kẻ đuổi', 'Điểm riêng'], ['Lão Quản Gia', 'Điếc tai trái; gõ gậy báo trước'],
       ['Thầy Bảy', 'Đang tụng là đang đi, ngừng tụng là đang nghe'],
       ['Quỷ Trùng', 'Theo ánh đèn; gõ móng ba nhanh một chậm trước khi vồ'],
       ['Chú Khải', 'Đi chậm, cầm đèn pin; bị tiếng gõ đánh lạc hướng'],
       ['Oán hồn Lụa', 'Chỉ tiến khi không bị nhìn thẳng']], [2600, 7300], first_bold=True)
table([['Đoạn đuổi', 'Chương', 'Phòng chính']] +
      [[c['name'], CH[step_ch[c['step']]], ', '.join(name(x) for x in c['rooms'])] for c in M['chases']],
      [3000, 1100, 5800])

H1('13. Điểm lưu và độ khó')
if not from_story('Điểm lưu', 'Điểm lưu (theo kịch bản)'):
    P('Đề xuất. Game tự lưu khi vào chương, sau mỗi vòng nến, sau mỗi câu đố, ngay trước mỗi đoạn đuổi; thêm một ô riêng '
      'trước khi mở Huyệt, không bị ghi đè, để xem đủ bốn kết thúc. Bị bắt hay rơi thì mất tối đa 3 phút.')
    table([['Đoạn đuổi', 'Chương', 'Hồi sinh ở', 'Được giữ'],
           *[[c['name'], CH[step_ch[c['step']]], name(room), 'Đồ, câu đố đã giải, vòng nến đã xong'] for c, room in RESPAWN]],
          [3300, 900, 3000, 2700], size=16)
    table([['Chương', 'Tốc độ kẻ đuổi so với Minh chạy', 'Nghe bước chạy', 'Thấy đèn'],
           ['1', '70%', '6 m', '8 m'], ['2', '75%', '8 m', '10 m'], ['3', '80%', '9 m', '10 m'],
           ['4', '85%', '10 m', '12 m'], ['5', '90%', '12 m', '12 m']], [1500, 4400, 2000, 2000], first_bold=True)
    P('Bị bắt ba lần liền ở một đoạn thì kẻ đuổi chậm đi 10% và nghe gần hơn 2 m, không báo cho người chơi.')

H1('14. Việc còn bỏ ngỏ')
for t in ['Chưa chơi thử: độ khó tìm đường, thời lượng, va chạm với đồ trong phòng.',
          'Đồ vật mới ghi theo hướng, chưa có tọa độ.',
          'Bước đầu tiên nên làm: dựng khối thô Mở đầu và Chương 1 (11 trong 39 chỗ) rồi cho 5 người chơi thử.',
          'Còn chờ bạn quyết (xem cuối kịch bản): người đã khuất có giúp khi dập nến không; cảnh khâu miệng cho thấy hay không; '
          'Thảo có lên hình không; chú Khải đầu thú hay biến mất; Hào siêu thoát hay bị giữ.']:
    bullet(t)

end_section(False)
H1('Phụ lục A: từng cửa theo mã (dành cho người dựng game)')
body.extend(appendix)
body.append(f'<w:p><w:pPr>{sect(True)}</w:pPr></w:p>')
H1('Phụ lục B: hiệu năng (dành cho người dựng game)')
P('GIẢ ĐỊNH, chờ bạn quyết: game chạy trong trình duyệt trên máy tính, dựng bằng three.js (WebGL) như bản game02 '
  'trong kho. Máy đích: PC tầm trung (card cỡ GTX 1660 hoặc RX 6600, RAM 16 GB), Chrome hoặc Edge, màn 1920 × 1080. '
  'Mọi con số dưới đây là ngân sách để làm và đo, chưa phải kết quả đo.')
table([['Chỉ tiêu (mỗi khung hình nếu không nói khác)', 'Mức phải giữ'],
       ['Tốc độ', '60 khung/giây (16,7 ms); 99% khung dưới 25 ms; không khung nào quá 33 ms khi đang chơi'],
       ['Lệnh vẽ (draw call), tính cả lượt đổ bóng', 'không quá 300'],
       ['Tam giác', 'không quá 600 000; mỗi nhân vật không quá 30 000'],
       ['Đèn đổ bóng', 'tối đa 2: đèn bão và một đèn dàn cảnh; bóng 1024 điểm ảnh'],
       ['Đèn động không đổ bóng', 'tối đa 6 đèn gần nhất; đèn xa thay bằng quầng sáng vẽ sẵn'],
       ['Bộ nhớ ảnh bề mặt', 'không quá 512 MB; ảnh tối đa 2048, nén KTX2'],
       ['Tải lần đầu / tải một vùng', 'không quá 60 MB và 10 giây / không quá 2 giây, nạp ngầm trước khi tới cửa'],
       ['Độ phân giải vẽ', 'như game02: tỉ lệ điểm ảnh tối đa 1,5, bề ngang vẽ tối đa 1600']],
      [3600, 6300], first_bold=True)
P('Đèn kiểu điểm đổ bóng phải vẽ cảnh sáu lần; đèn bão nên dùng đèn chiếu rọi theo hướng nhìn cho phần bóng. '
  'Thư mục nhân vật và cảnh của game02 đang cỡ 200 MB, nên phải nén lưới (Meshopt) và ảnh trước khi đưa lên web.')
ZONE5 = {'Trước': ['g_yard', 'g_tank', 'g_pond', 'g_pomelo'],
         'Lõi năm gian': ['g_hien', 'g_hien_e', 'm_w', 'm_ta', 'm_giua', 'm_huu', 'm_dong', 'b_w', 'b_ta', 'b_giua', 'b_dong', 'a_loft', 'a_mai_tay', 'a_mai_giua', 'u_kcellar', 'u_tomb'],
         'Sau': ['g_back_w', 'g_back_e', 'g_rear', 'g_herb', 'g_shrine', 'g_grave', 'a_herb', 'u_crypt'],
         'Tây': ['g_alleyW', 'g_kyard', 'g_feast', 'g_mill', 'a_granary', 'u_rice'],
         'Đông': ['g_alleyE', 'g_dye', 'g_servant', 'g_punish', 'a_dye']}
zone_of = {i: z for z, ids in ZONE5.items() for i in ids}
assert set(zone_of) == set(R)
H2('Nạp theo 5 vùng')
P('Giữ trong bộ nhớ vùng đang đứng và vùng Lõi; vùng kề nạp ngầm khi người chơi đến gần cửa ranh giới. Trong một vùng '
  'chỉ vẽ phòng đang đứng, phòng kề qua cửa mở và phòng thấy qua khe.')
table([['Vùng', 'Gồm các phòng số', 'Cửa ranh giới với Lõi và vùng khác (số phòng)']] +
      [[z, ', '.join(str(NUM[i]) for i in sorted(ids, key=NUM.get)),
        ' · '.join(f"{NUM[l['from']]}–{NUM[l['to']]}" for l in L if (l['from'] in ids) != (l['to'] in ids))]
       for z, ids in ZONE5.items()], [1700, 3200, 5000], size=16, first_bold=True)
table([['Chỗ nặng', 'Vì sao', 'Cách xử lý'],
       ['Gác Phơi Vải', 'Bốn hàng vải chồng nhau, đèn hắt bóng', 'Lay vải bằng dịch đỉnh trong shader, không mô phỏng vải; tối đa 4 lớp chồng; bóng người thứ hai là ảnh chiếu'],
       ['Nhìn từ Gác Mái xuống', 'Vẽ hai tầng cùng lúc', 'Khe hẹp; tầng dưới dùng bản đơn giản, không đổ bóng'],
       ['Bóng bình phong', 'Năm nến cùng đổ bóng', 'Nến không đổ bóng; chữ là ảnh bóng dựng sẵn theo từng nấc'],
       ['Sân Giếng 22 × 18 m, vườn bưởi, vườn thuốc', 'Nhiều cây lá, mưa', 'Vẽ gộp bản sao (instancing); cây xa dùng ảnh phẳng; mưa chỉ quanh người chơi'],
       ['Đường Hầm và Hầm Cốt', 'Hàng trăm hũ', 'Ba mẫu hũ vẽ gộp; kệ che khuất nhau'],
       ['Năm gian khi dập nến', 'Nhiều ngọn nến', 'Ngọn lửa là ảnh động; một đèn gộp cho mỗi mâm'],
       ['Vòng 2: cả buồng giăng sợi đỏ', 'Hàng nghìn sợi mảnh', 'Gộp thành vài lưới phẳng có hoa văn sợi; chỉ sợi gần người chơi là hình thật; không đổ bóng'],
       ['Vòng 3: 36 ngăn đóng mở và khói', 'Nhiều vật động, khói chồng lớp', '36 ngăn vẽ gộp một lần, chuyển động tính trên card đồ họa; va chạm chỉ bật cho ngăn gần; khói tối đa 3 lớp'],
       ['Vòng 5: sàn nghiêng, cột và rễ đổ', 'Vật lý và đổ bóng cùng lúc', 'Chuyển động dựng sẵn, không mô phỏng; đổi sang bản gãy tại một thời điểm che bằng bụi']],
      [2500, 2300, 5100], first_bold=True)
H2('Chia 16,7 mili giây của một khung')
table([['Phần', 'Ngân sách'], ['Vẽ (kể cả bóng)', '10 ms'], ['Logic, hành vi, tìm đường (tìm đường chạy 4 lần mỗi giây)', '2,5 ms'],
       ['Va chạm', '1,5 ms'], ['Âm thanh trên luồng chính', '1 ms'], ['Dự phòng', '1,7 ms']], [6600, 3300], first_bold=True)
P('Tiếng: tối đa 24 cùng lúc, chỉ 8 tiếng quan trọng nhất dùng định vị HRTF, còn lại chia trái phải.')
P('Mức đồ họa Thấp cho máy yếu: bề ngang vẽ 1280, một đèn đổ bóng 512, bỏ sương và hạt phim, khung đích 45 khung/giây; bóng đổ dùng để giải đố (bình phong) giữ nguyên.')
H2('Cách đo')
for t in ['Bật bảng số trong bản thử: thời gian khung hình, renderer.info (lệnh vẽ, tam giác, số ảnh).',
          'Đi một lộ trình cố định của từng chương trên máy đích; ghi khung chậm nhất và chỗ xảy ra; soi bằng tab Performance của trình duyệt.',
          'Đo riêng 9 chỗ nặng ở trên; chơi liền 30 phút để xem bộ nhớ có tăng mãi không (quên giải phóng khi đổi vùng).',
          'Chưa đạt thì chưa qua mốc. Giảm theo thứ tự: độ phân giải vẽ, cỡ bóng, số đèn, rồi mới tới hình khối.']:
    bullet(t)

H1('Phụ lục C: phòng lỗi (dành cho người dựng game)')
table([['Lỗi', 'Cách chặn', 'Cách thử'],
       ['Kẻ đuổi đứng im hoặc kẹt', '3 giây không tiến thì tính lại đường; 8 giây thì về điểm tuần gần nhất ngoài tầm nhìn', 'Đặt ghế chắn đường; dụ vào từng góc'],
       ['Kẻ đuổi chặn lối duy nhất', 'Không đứng ở cửa độc đạo quá 10 giây; không đi qua cửa đã sập', 'Nấp trong phòng một cửa 2 phút'],
       ['Người chơi kẹt góc', 'Khe đi được rộng ít nhất 1,0 m; khối va chạm đơn giản; menu “Gỡ kẹt” đưa về chỗ đứng cuối', 'Cà sát mọi vật cản, nhất là ngõ 2 m'],
       ['Rơi khỏi xà, lọt sàn', 'Ghi chỗ đứng an toàn cuối; thấp hơn sàn 1 m thì đưa về đó', 'Nhảy và chạy lệch trên xà, thang'],
       ['Mất vật phẩm nhiệm vụ', 'Không vứt được, không rơi xuống giếng hay ao; tải lại thì kiểm túi, thiếu thì đặt lại chỗ cũ', 'Tải lại ngay sau khi nhặt; bị bắt khi đang cầm'],
       ['Chân nến đang vác', 'Đặt xuống có dấu, không xuyên tường; bị bắt thì về chỗ đặt cuối', 'Đặt sát tường, trong cửa, trên thang'],
       ['Cửa đè lên người', 'Cửa sập chỉ đóng khi ngưỡng trống (người và kẻ đuổi); đang đứng trong ngưỡng thì đẩy nhẹ sang phía đúng', 'Đứng giữa ngưỡng ở mọi cửa đổi trạng thái (mục 11)'],
       ['Kẹt tiến trình (softlock)', 'Mọi thay đổi cửa lấy từ map.json; lưu trọn trạng thái cửa, đồ, việc đã xong', 'Chạy check_map.py; làm sai thứ tự; tải lại giữa chừng'],
       ['Tải lại giữa cảnh dàn dựng', 'Cảnh chạy lại từ đầu hoặc coi như xong, không dở dang', 'Tắt trang giữa mỗi cảnh lớn rồi mở lại'],
       ['Đóng tab, mất tập trung', 'Tự tạm dừng; lưu trong trình duyệt, có nút xuất tệp lưu', 'Đổi tab khi đang bị đuổi'],
       ['Khải không tới được chỗ ôm giữ (vòng 5)', 'Sau 4 giây không tới thì đặt Khải ở cột gần Quỷ Trùng nhất, ngoài tầm nhìn; nhịp ôm không phụ thuộc đường đi', 'Kéo Quỷ Trùng vào từng góc rồi chờ nhịp 3'],
       ['Người dẫn đường bị kẹt (bóng Tín, cụ Cẩn, Lụa, bóng bố)', 'Họ không có va chạm; đi theo điểm vẽ sẵn; người chơi ở xa quá 8 m thì đứng đợi', 'Đứng chắn, quay lui, đi đường khác'],
       ['Cối, sào, ngăn tủ động kẹp người', 'Vật động gặp người thì dừng và đẩy về phía an toàn; không gây chết', 'Đứng trong đường đi của từng vật'],
       ['Câu đố làm dở khi bị bắt (gạo đã rải, bình phong đã xoay, thoi đã kéo)', 'Câu đố chưa xong thì trả về trạng thái đầu; câu đã xong giữ nguyên', 'Để bị bắt giữa từng câu đố'],
       ['Tệp lưu cũ sau khi bản đồ đổi', 'Ghi số phiên bản bản đồ; khác phiên bản thì đưa về điểm đầu chương, giữ đồ đã nhặt', 'Tải tệp lưu của bản trước']],
      [2500, 4600, 2800], first_bold=True)
P(f'check_map.py đã kiểm, nói bằng lời thường: phòng không chồng nhau; đồ vật không bịt cửa; thử mọi thứ tự làm việc '
  f'mà không kẹt; đủ bốn kết thúc. Nó KHÔNG kiểm va chạm, kẻ đuổi hay hình ảnh. Phải ĐẠT sau mỗi lần đổi bản đồ.')
P('Thử tự động: một bot đi đúng lộ trình từng chương (danh sách bước trong map.json), tương tác theo thứ tự, mỗi đêm chạy một lần; bot đứng yên quá 30 giây hoặc rơi khỏi sàn là lỗi. Bot bị tắt kẻ đuổi cho lượt kiểm đường và bật cho lượt kiểm tải lại.')
H2('Danh sách thử tay')
table([['Chương', 'Phải thử', 'Đạt'],
       ['Mở đầu', 'Bốn góc Sân Giếng; giàn mướp đổ khi đang đứng dưới; xoay khóa sai', '☐'],
       ['1', 'Nhảy lỗ thóc rồi tải lại; thang gác kho đổ; bị Quản Gia bắt ở mỗi cửa', '☐'],
       ['2', 'Đứng ở nắp gác khi sập; mất dấu Lụa; thang hầm; tải lại giữa cảnh chú Khải', '☐'],
       ['3', 'Lạc trong giàn nong; giàn đổ khi đang đứng ở lối; cân sai nhiều lần', '☐'],
       ['4', 'Vác đủ 5 chân nến qua Hiên Đông; rơi khỏi xà; then sập khi đứng trong ngưỡng', '☐'],
       ['5', 'Dập năm vòng, bị bắt ở mỗi vòng; rễ đội thành bậc; cả bốn kết thúc từ ô lưu riêng', '☐']],
      [1200, 7900, 800], first_bold=True)


# ------------------------------------------------------------------ đóng gói
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
document = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>{"".join(body)}{sect(False)}</w:body></w:document>'
styles = zipfile.ZipFile(os.path.join(os.path.dirname(ROOT), 'thiet-ke-can-nha.docx')).read('word/styles.xml')
footer = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {NS}><w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
          '<w:fldSimple w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>')
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
rels = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="styles" Type="{REL}/styles" Target="styles.xml"/>'
        f'<Relationship Id="footer" Type="{REL}/footer" Target="footer1.xml"/>'
        + ''.join(f'<Relationship Id="img{i}" Type="{REL}/image" Target="media/img{i}.png"/>' for i in range(1, len(media) + 1))
        + '</Relationships>')
CT = 'application/vnd.openxmlformats-officedocument.wordprocessingml'
types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         '<Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
         f'<Override PartName="/word/document.xml" ContentType="{CT}.document.main+xml"/>'
         f'<Override PartName="/word/styles.xml" ContentType="{CT}.styles+xml"/>'
         f'<Override PartName="/word/footer1.xml" ContentType="{CT}.footer+xml"/></Types>')
root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             f'<Relationship Id="rId1" Type="{REL}/officeDocument" Target="word/document.xml"/></Relationships>')
out = os.path.join(HERE, 'thiet-ke-can-nha-v3.docx')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', types)
    z.writestr('_rels/.rels', root_rels)
    z.writestr('word/_rels/document.xml.rels', rels)
    z.writestr('word/document.xml', document)
    z.writestr('word/styles.xml', styles)
    z.writestr('word/footer1.xml', footer)
    for i, (_, data) in enumerate(media, 1):
        z.writestr(f'word/media/img{i}.png', data)

# kiểm tra lại tệp vừa ghi
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    for part in z.namelist():
        if part.endswith(('.xml', '.rels')):
            ET.fromstring(z.read(part))
    for i, (f, data) in enumerate(media, 1):
        assert z.read(f'word/media/img{i}.png') == open(SRC[i - 1], 'rb').read(), f
    blips = document.count('<a:blip ')
    assert blips == len(media)
print(f'OK {out}: {os.path.getsize(out)} bytes, {len(R)} không gian, {len(media)} ảnh, '
      f'{len(changing)} lối đổi trạng thái, {len(free)} lối luôn mở')

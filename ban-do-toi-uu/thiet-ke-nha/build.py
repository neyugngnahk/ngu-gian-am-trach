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
body, media = [], []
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


def image(fname, caption, max_w_cm, max_h_cm):
    path = os.path.join(MAP, fname)
    data = open(path, 'rb').read()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        sys.exit('Không phải PNG: ' + fname)
    w, h = struct.unpack('>II', data[16:24])
    k = min(max_w_cm * 360000 / w, max_h_cm * 360000 / h)
    cx, cy = int(w * k), int(h * k)
    media.append((fname, data))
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
          'Mục 6 đến 8: vật liệu, màu, ánh sáng.',
          'Mục 9: từng không gian một. Mục 10: cửa nào mở ở chương nào. Mục 11 và 12: kẻ săn và việc còn bỏ ngỏ.']:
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
       ['Đông (Nhà Nhuộm, gia nhân, Ngõ Đông)', 'Sào vải', 'Sào vải chàm trên Gác Phơi', 'Mõ vọng từ lũy tre']],
      [3300, 1700, 2600, 2300], first_bold=True)
for t in ['Không có bản đồ cho sẵn: Minh có sổ tay, đi qua phòng nào tự vẽ phòng đó kèm hình nhớ của khu.',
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
P('Số trên hình trùng với số phòng ở mục 2, 9 và 10. Kích thước theo mét.')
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
          ('Đèn dầu lạc 1906', 'E69C44', 'Ký ức'), ('Huyết dụ (độc quyền)', '5E1017', 'Chỉ trên áo của Quỷ Trùng')]
table([['Tên', 'Mã màu', 'Mẫu', 'Dùng cho']] + [[a, '#' + b, '', c] for a, b, c in colors],
      [2600, 1400, 1200, 4700], fills={(i + 1, 2): c[1] for i, c in enumerate(colors)})
P('Màu huyết dụ (đỏ sẫm ngả tím) không dùng cho bất cứ thứ gì khác: người chơi thấy nó là biết phải sợ.')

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

H1('9. Từng không gian')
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
        rows.append(['Đổi theo chương', ' · '.join(f'{CH[k]}: {v}' for k, v in sorted(d['changes'].items())) or 'Không đổi.'])
        table(rows, [2000, 7900], header=False, first_bold=True)
        table([['Đồ vật', 'Chỗ đặt', 'Để làm gì']] + [list(o) for o in d['objs']], [3700, 2200, 4000])
end_section(False)

H1('10. Cửa và khóa theo chương')
P('“Mở”: đi được suốt chương. “Mở ra”: đầu chương còn đóng, trong chương mở. “Mở rồi đóng”: ngược lại. '
  '“Đóng”: cả chương không qua được. “Đổi trong chương”: đóng mở hơn một lần. Tính theo đường chơi đúng thứ tự, '
  'nhặt đủ đồ tùy chọn. Then một phía chỉ tính là mở sau khi người chơi đã gỡ. Thang gian Thờ xuống Huyệt gãy: '
  'chỉ đi xuống được cho tới khi thắp vòng 5.')
rows = [['Mã', 'Từ', 'Đến', 'Loại', 'Điều kiện'] + CH]
for l in sorted(changing, key=lambda l: l['id']):
    rows.append([l['id'], name(l['from']), name(l['to']), TYPE[l['type']], condition(l)] + [state(l, c) for c in range(6)])
COL = {'Mở': 'E2EFD9', 'Đóng': 'F4DDD8'}
fills = {(i, j): COL.get(v, 'FCF0C8') for i, row in enumerate(rows) if i for j, v in enumerate(row) if j >= 5}
table(rows, [700, 3000, 3000, 1500, 5700] + [1250] * 6, size=16, fills=fills)
H2('Lối luôn mở')
table([['Mã', 'Từ', 'Đến', 'Loại']] + [[l['id'], name(l['from']), name(l['to']), TYPE[l['type']]] for l in free],
      [900, 6200, 6200, 3000], size=16)
end_section(True)

H1('11. Kẻ săn và chỗ rượt đuổi')
P('Lão Quản Gia và Thầy Bảy chỉ có trong ký ức 1906. Bốn kẻ đuổi dùng chung một cách hoạt động: đi theo đường vẽ sẵn, '
  'nghe tiếng, thấy thì đuổi, mất dấu thì quay về, bắt được thì tải lại.')
table([['Kẻ đuổi', 'Điểm riêng'], ['Lão Quản Gia', 'Điếc tai trái; gõ gậy báo trước'],
       ['Thầy Bảy', 'Đang tụng là đang đi, ngừng tụng là đang nghe'],
       ['Quỷ Trùng', 'Theo ánh đèn; gõ móng ba nhanh một chậm trước khi vồ'],
       ['Chú Khải', 'Đi chậm, cầm đèn pin; bị tiếng gõ đánh lạc hướng'],
       ['Oán hồn Lụa', 'Chỉ tiến khi không bị nhìn thẳng']], [2600, 7300], first_bold=True)
step_ch = {s['id']: s['chapter'] for s in STEPS}
table([['Đoạn đuổi', 'Chương', 'Phòng chính']] +
      [[c['name'], CH[step_ch[c['step']]], ', '.join(name(x) for x in c['rooms'])] for c in M['chases']],
      [3000, 1100, 5800])

H1('12. Việc còn bỏ ngỏ')
for t in ['Chưa chơi thử: độ khó tìm đường, thời lượng, va chạm với đồ trong phòng.',
          'Đồ vật mới ghi theo hướng, chưa có tọa độ.',
          'Bước đầu tiên nên làm: dựng khối thô Mở đầu và Chương 1 (11 trong 39 chỗ) rồi cho 5 người chơi thử.',
          'Còn chờ bạn quyết (xem cuối kịch bản): người đã khuất có giúp khi dập nến không; cảnh khâu miệng cho thấy hay không; '
          'Thảo có lên hình không; chú Khải đầu thú hay biến mất; Hào siêu thoát hay bị giữ; đội làm game mấy người.']:
    bullet(t)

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
        assert z.read(f'word/media/img{i}.png') == open(os.path.join(MAP, f), 'rb').read(), f
    blips = document.count('<a:blip ')
    assert blips == len(media)
print(f'OK {out}: {os.path.getsize(out)} bytes, {len(R)} không gian, {len(media)} ảnh, '
      f'{len(changing)} lối đổi trạng thái, {len(free)} lối luôn mở')

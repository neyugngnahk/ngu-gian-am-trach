# -*- coding: utf-8 -*-
"""Dựng thiet-ke-can-nha-v2.docx từ ../map.json, ../*.png và noi_dung_khong_gian.py.

Chạy: python build.py   (chỉ dùng thư viện chuẩn)
"""
import json, os, struct, sys, zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, HERE)
from noi_dung_khong_gian import ROOMS, STORY

M = json.load(open(os.path.join(ROOT, 'map.json'), encoding='utf-8'))
R = {r['id']: r for r in M['rooms']}
L, STEPS = M['links'], M['steps']
missing = sorted(set(R) - set(ROOMS))
extra = sorted(set(ROOMS) - set(R))
if missing or extra:
    sys.exit(f'Mô tả lệch map.json. Thiếu: {missing}; thừa: {extra}')
# cùng cách đánh số với draw_map.py
NUM = {r['id']: i + 1 for i, r in enumerate(sorted(M['rooms'], key=lambda r: (r['level'], r['z'], r['x'])))}
CH = ['Mở đầu', 'Ch.1', 'Ch.2', 'Ch.3', 'Ch.4', 'Ch.5']
LEVEL = {-1: 'Tầng ngầm (-2,5 m)', 0: 'Mặt đất (0,0 m)', 1: 'Gác và mái (+3,5 m)'}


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
    path = os.path.join(ROOT, fname)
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


# ------------------------------------------------------------- trạng thái lối đi
TYPE = {'gate': 'Cổng ngõ', 'arch': 'Lối mở', 'door': 'Cửa', 'lock': 'Cửa khóa', 'bolt': 'Then một phía',
        'ladder': 'Thang', 'drop': 'Nhảy xuống', 'trapdoor': 'Cửa sập', 'hatch': 'Cửa nhỏ / vách',
        'beam': 'Xà trên mái', 'rope': 'Thang dây'}
FLAG = {'ring1': 'vòng nến 1', 'ring2': 'vòng nến 2', 'ring3': 'vòng nến 3', 'ring4': 'vòng nến 4',
        'thiencan': 'giải khóa Thiên Can', 'hatch_open': 'đã mở Huyệt', 'rope_down': 'thả thang dây'}


def condition(l):
    c = []
    if l.get('lock'):
        c.append(l['lock'])
    req = [FLAG.get(q, q) for q in l.get('requires', [])]
    if req:
        c.append('cần ' + ', '.join(req))
    if l['type'] == 'bolt':
        c.append(f"chỉ gỡ từ phòng {NUM[l['bolt_from']]}")
    if l.get('oneway'):
        c.append(f"một chiều {NUM[l['from']]} → {NUM[l['to']]}")
    if l.get('note'):
        c.append(l['note'])
    return '; '.join(c) or 'không'


def changes_state(l):
    return bool(l.get('requires') or l.get('lock') or l.get('sealed_by') or l.get('oneway')
                or l['type'] == 'bolt' or l.get('chapter_opens'))


def state(l, ch):
    o = l.get('chapter_opens', 0)
    if ch < o:
        return {'bolt': 'Then', 'lock': 'Khóa', 'door': 'Đóng', 'gate': 'Đóng'}.get(l['type'], 'Chưa')
    s = 'Mở*' if ch == o and (l.get('requires') or l['type'] == 'bolt' or o) else 'Mở'
    if l.get('oneway'):
        s += ' (1 chiều)'
    if ch == 5 and l.get('sealed_by') == 'ring5':
        s += ' / Sập'
    return s


# ------------------------------------------------------------------ nội dung
levels = {v: [r for r in M['rooms'] if r['level'] == v] for v in (0, 1, -1)}
area = {v: sum(r['width'] * r['depth'] for r in rs) for v, rs in levels.items()}
total_area = sum(area.values())
walk = total_area - sum(r.get('blocked_m2', 0) for r in M['rooms'])
now = M['meta']['current_walkable_m2']['total']

P('NGŨ GIAN ÂM TRẠCH — Thiết kế căn nhà (bản 2, khu nhà mở rộng)', 'Title')
P('Tài liệu cho đội dựng cảnh và họa sĩ. Vẫn là ngôi nhà ấy, nay là cả khu nhà: năm gian, buồng sau, ngõ hậu, '
  'các sân, gác mái và hầm. Bố cục, kích thước, lối nối, khóa lấy từ ban-do-moi/map.json; cốt truyện theo '
  'story/cot-truyen-v3.md. Mô tả mỹ thuật và vị trí đồ vật trong từng phòng là đề xuất để greybox, chưa chơi thử.')

H1('1. Vai trò và khí chất của căn nhà')
P('Căn nhà là một nhân vật không biết nói. Nó không phải chỗ ma ở mà là một cái máy: dựng lên để giữ một người '
  'dưới đất và cứ 30 năm lại ăn một người nữa. Mọi cột, then, bàn thờ đều phục vụ việc đó. Khu nhà mở rộng là '
  'phần thân của cái máy: ngõ để dẫn đi vòng, then để nhốt, hầm để rễ lan.')
table([['Lớp', 'Người chơi thấy', 'Sự thật'],
       ['Lúc mới vào', 'Nhà thờ họ cũ, cần thắp nến cho tổ tiên siêu thoát', 'Năm gian là năm chốt của một cái khóa'],
       ['Giữa game', 'Nhà đang “thức”: cửa đóng, đồ xê dịch, đường đổi', 'Mỗi vòng nến mở một chốt'],
       ['Cuối game', 'Nhà siết lại quanh Cột Trấn, cửa sập cả', 'Thứ bị nhốt đang đòi người thế chỗ']],
      [1900, 4000, 4000])
P('Khí chất: thấp, tối, sâu, kín. Mái sà xuống khiến người chơi vô thức cúi đầu. Đẹp trước, sợ sau: phải là một '
  'ngôi nhà từng có người sống, từng ấm, rồi bị bỏ. Ba cảm giác cần giữ: bị quan sát (khe vách, khe sàn gác), '
  'bị nhốt (then cửa, cổng xích), lặp lại (đồ vật giống nhau giữa 1906, 1996 và 2026).')

H1('2. Tổng thể, hướng và kích thước')
table([['Hạng mục', 'Thông số'],
       ['Hướng', 'Mặt nhà quay về Nam, sân giếng phía trước. Trên mặt bằng phía Bắc ở trên.'],
       ['Số không gian', f"{len(R)}: mặt đất {len(levels[0])}, gác và mái {len(levels[1])}, ngầm {len(levels[-1])}"],
       ['Diện tích sàn', f"mặt đất {n(area[0])} m², gác {n(area[1])} m², ngầm {n(area[-1])} m², tổng {n(total_area)} m²"],
       ['Đi được (ước tính)', f"{walk:.0f} m²; bản hiện tại {n(now)} m² (khoảng {n(round(walk / now, 1))} lần)"],
       ['Cao độ', 'Sàn 0,0 · xà gác +3,5 · đỉnh nóc +5,2 · hầm -2,5'],
       ['Cửa', 'Cao 1,9 m, ngưỡng gỗ cao 25 cm (phải bước qua)'],
       ['Cột', 'Cột cái 35 cm, cột quân 28 cm, cột hiên 22 cm, kê đá xanh; Cột Trấn 45 cm'],
       ['Ghi chú', 'Lớn hơn nhà cổ thật để đi lại góc nhìn thứ nhất không bị kẹt. Kiểm lại khi greybox.']],
      [2200, 7700], first_bold=True)

H1('3. Nguyên tắc đường đi kiểu mê cung và định vị')
for t in ['Năm gian không còn là một hàng đi thẳng: cửa hiên và cửa vách cài từ trong, phải vòng ra ngõ hậu, lên gác hoặc xuống hầm.',
          'Then một phía mở xong thành đường tắt; lối nhảy xuống và nắp hầm một chiều buộc đi tiếp.',
          'Mỗi lần chặn phải nhìn thấy được lý do: then sập, giàn đổ, ngói sập, giấy bùa, xích mới.',
          'Mỗi không gian có một mốc nhận diện riêng (bảng dưới). Người chơi không cần bản đồ vẫn biết mình đã qua đâu.',
          'Ánh ấm chỉ đặt ở chỗ đáng tới; hành lang để tối để mốc sáng dẫn đường.']:
    bullet(t)
table([['Số', 'Không gian', 'Mốc nhận diện (map.json)', 'Rộng × sâu (m)', 'Tầng']] +
      [[NUM[i], R[i]['name'], R[i].get('landmark', '—'), f"{n(R[i]['width'])} × {n(R[i]['depth'])}",
        {0: 'đất', 1: 'gác', -1: 'ngầm'}[R[i]['level']]] for i in sorted(R, key=NUM.get)],
      [600, 2900, 3900, 1500, 1000], size=16)
end_section(False)

H1('4. Mặt bằng')
P('Số trên hình trùng với số phòng trong mục 9 và 10. Kích thước theo mét.')
for i, (f, c) in enumerate([('mat-bang-tang-0.png', 'Mặt đất'), ('mat-bang-tang-gac.png', 'Gác và mái'),
                            ('mat-bang-tang-ham.png', 'Tầng ngầm')], 1):
    if i > 1:
        pagebreak()
    image(f, f'Hình {i}. {c}', 39, 24.5)
pagebreak()
H1('5. Lộ trình theo chương')
for ch in range(6):
    if ch:
        pagebreak()
    H2(CH[ch])
    image(f'lo-trinh-chuong-{ch}.png', f'Hình {4 + ch}. Lộ trình {CH[ch]}', 39, 22.5)
end_section(True)

H1('6. Kết cấu và vật liệu chung')
table([['Bộ phận', 'Mô tả', 'Dấu vết thời gian (2026)', 'Năm 1906'],
       ['Mái', 'Ngói mũi hài, rui mè tre, bờ nóc đắp vữa', 'Ngói vỡ, trăng lọt thành vệt, dột', 'Ngói kín, khói đèn ám vàng'],
       ['Khung', 'Lim, vì kèo chồng rường, chạm lá lật ở đầu bẩy', 'Mối, nứt chân chim, rỉ nhựa sẫm', 'Gỗ mới, còn thơm, vết đục rõ'],
       ['Vách', 'Ván bưng đố lụa; tường hậu gạch trát vôi', 'Vôi bong, ố mốc, vết cào', 'Vôi trắng ngà'],
       ['Nền trong nhà', 'Gạch Bát Tràng đỏ 30 cm; sàn ván ở Gian Giữa', 'Rêu, gạch vỡ kêu, ván võng', 'Gạch lau bóng'],
       ['Cửa trước', 'Cửa bức bàn (Tả, Giữa, Hữu); cửa ván đơn ở hai chái', 'Bản lề rít, then mục', 'Then chắc, giấy đỏ dán'],
       ['Cửa vách', 'Cửa ván giữa các gian, chốt then ngang', 'Phần lớn bị chốt một phía', 'Mở thông'],
       ['Tường bao, ngõ (mới)', 'Gạch trần và trát vôi, mái ngói nhỏ che đầu tường', 'Rêu chân tường, sụt từng mảng', 'Vôi mới, ngõ quét sạch'],
       ['Sân, vườn (mới)', 'Gạch nghiêng, đất nện, luống, ao', 'Cỏ mọc khe gạch, lá mục', 'Gọn, có người làm'],
       ['Nhà phụ (mới)', 'Cột tre hoặc gỗ tạp, phên nứa, mái rạ', 'Mái sập một phần, phên rách', 'Lành, đầy đồ nghề'],
       ['Hầm (mới)', 'Gạch vòm thấp, đất nện, vì chống lim, vách kè', 'Nước rịn, rễ xuyên trần', 'Khô, có kệ và đèn']],
      [1700, 2900, 2800, 2500], first_bold=True)

H1('7. Bộ modular')
P('Dựng khu nhà lớn bằng ít mảnh: khác biệt giữa các nơi đến từ đồ vật, ánh sáng, decal và mốc nhận diện.')
table([['Nhóm', 'Mảnh', 'Biến thể', 'Dùng ở'],
       ['Khung nhà', 'Cột, vì kèo, xà', 'Cột 3 cỡ', 'Năm gian, buồng, hiên, gác'],
       ['Vách gỗ', 'Tấm vách 1 m và 2 m', 'lành, thủng, cào, có khe nhìn', 'Trong nhà'],
       ['Cửa', 'Cánh bức bàn, cửa ván, then', 'mở, then, niêm, sập', 'Mọi lối trong nhà'],
       ['Mái', 'Mảng ngói, rui mè', 'lành, thủng, sập', 'Toàn khu'],
       ['Nền', 'Gạch 30 cm, ván, đất nện', 'lành, vỡ, rêu, ngập', 'Toàn khu'],
       ['Tường bao', 'Đoạn tường 2 m, góc, đầu mái', 'lành, sụt, rêu', 'Ngõ, sân'],
       ['Cổng ngõ', 'Khung gạch cuốn + cánh', 'then gỗ, xích, đóng theo vòng nến', 'Ngõ, sân'],
       ['Đồ chắn tầm nhìn', 'Chum, vại, cót, phên, sào vải, giàn', 'đứng, đổ, vỡ', 'Sân, nhà phụ, gác'],
       ['Đường trên cao', 'Thang, ván cầu, xà 25 cm, lỗ sàn', 'lành, mục, gãy', 'Gác và mái'],
       ['Đường ngầm', 'Đoạn cống, vì chống, vách kè, rễ', 'thẳng, góc, ngã ba', 'Tầng ngầm'],
       ['Chỗ nấp', 'Gầm (cao 35 cm trở lên), sau vật, trong chum', 'bị lục, không bị lục', 'Theo danh sách từng phòng']],
      [1900, 3000, 2600, 2400], first_bold=True)

H1('8. Bảng màu và ánh sáng')
colors = [('Gỗ lim cổ', '2F2117', 'Khung, vách, cửa'), ('Gỗ lim tối', '1A110C', 'Cột Trấn, quan tài'),
          ('Ngói mũi hài', '5E3A2B', 'Mái'), ('Tường vôi cũ', '8E8879', 'Vách, tường bao'),
          ('Rêu mốc ẩm', '4E5645', 'Chân tường, sân, ao'), ('Gạch Bát Tràng', '6A3528', 'Nền'),
          ('Sơn son bong', '7C251C', 'Đồ thờ'), ('Thếp vàng cũ', 'B48D3C', 'Hoành phi, hương án'),
          ('Đồng lên ten', '5B644B', 'Đỉnh, hạc, chân nến'), ('Trăng lạnh', '7F95AB', 'Ánh ngoài trời'),
          ('Đêm mưa', '2A3642', 'Bóng tối ngoài trời'), ('Đèn dầu / nến', 'E0903E', 'Đèn bão, nến'),
          ('Lửa sáng', 'F2C06B', 'Lõi lửa'), ('Đèn dầu lạc 1906', 'E69C44', 'Ký ức'),
          ('Huyết dụ (độc quyền)', '5E1017', 'Chỉ trên áo của Quỷ Trùng (Hào)')]
table([['Tên', 'Mã màu', 'Mẫu', 'Dùng cho']] + [[a, '#' + b, '', c] for a, b, c in colors],
      [2600, 1400, 1200, 4700], fills={(i + 1, 2): c[1] for i, c in enumerate(colors)})
table([['Vùng', 'Nguồn sáng', 'Ý đồ'],
       ['Sân, vườn, ngõ ngoài trời', 'Trăng bạc, mưa phùn', 'Lạnh, thoáng nhưng không lối ra'],
       ['Năm gian', 'Than, đèn thờ, đèn bão, nến', 'Ấm cục bộ giữa nền tối'],
       ['Buồng sau, hậu tẩm', 'Khe vách', 'Kín, bị theo dõi'],
       ['Gác và mái', 'Vệt trăng qua ngói vỡ', 'Đánh dấu chỗ đặt chân'],
       ['Tầng ngầm', 'Chỉ đèn người chơi', 'Mất phương hướng'],
       ['Ký ức 1906', 'Đèn dầu lạc ấm, ngói kín', 'Nhận ra ngay là quá khứ']],
      [2900, 3200, 3800], first_bold=True)
P('Hạt phim rất nhẹ, sương ẩm và khói hương mỏng. Không dùng mã huyết dụ cho đồ vật, vải hay ánh sáng khác.')

H1('9. Từng không gian, từng đồ vật')
ZONES = [('san', 'Vùng sân trước'), ('nha', 'Năm gian và hiên'), ('buong', 'Lớp buồng sau'), ('hau', 'Ngõ hậu'),
         ('bac', 'Khu bắc'), ('dong', 'Khu đông'), ('tay', 'Khu tây'), ('gac', 'Gác'), ('mai', 'Gác mái'), ('ham', 'Tầng ngầm')]
used = {r['zone'] for r in M['rooms']}
labels = dict(ZONES)
order = [z for z, _ in ZONES if z in used] + sorted(used - set(labels))
HIDE = {}
for h in M['hiding_spots']:
    HIDE.setdefault(h['room'], []).append(h['spot'])
for z in order:
    H2(labels.get(z, 'Vùng ' + z))
    for r in sorted((r for r in M['rooms'] if r['zone'] == z), key=lambda r: NUM[r['id']]):
        i, d = r['id'], ROOMS[r['id']]
        H3(f"{name(i)} ({i})")
        exits = []
        for l in L:
            for a, b in ((l['from'], l['to']), (l['to'], l['from'])):
                if a != i or (l.get('oneway') and a != l['from']):
                    continue
                extra_note = '' if not changes_state(l) or condition(l) == 'không' else f': {condition(l)}'
                exits.append(f"{name(b)} [{TYPE.get(l['type'], l['type'])}{extra_note}]")
        hide = d['hide']
        if i in HIDE:
            hide = 'map.json: ' + ', '.join(HIDE[i]) + '.'
            if not d['hide'].startswith('Không'):
                hide += ' Gợi ý thêm: ' + d['hide']
        else:
            hide = 'map.json không đánh dấu. ' + ('' if d['hide'].startswith('Không') else 'Đề xuất: ') + d['hide']
        rows = [['Kích thước', f"{n(r['width'])} × {n(r['depth'])} m ({n(r['width'] * r['depth'])} m²) · {LEVEL[r['level']]}"],
                ['Công năng', r['purpose']], ['Mốc nhận diện', r.get('landmark', '—')],
                ['Khí chất', d['mood']], ['Ánh sáng', d['light']], ['Âm thanh', d['sound']],
                ['Lối ra', ' · '.join(exits) or '—'], ['Chỗ nấp', hide]]
        acts = [f"{CH[s['chapter']]}: {s['action']}" + (' (tùy chọn)' if s.get('optional') else '')
                + (f" → {', '.join(s['gives'])}" if s.get('gives') else '') for s in STEPS if s['room'] == i]
        if acts:
            rows.append(['Việc và vật phẩm', ' · '.join(acts)])
        if i in STORY:
            rows.append(['Dấu vết cốt truyện', STORY[i]])
        ch = d['changes']
        rows.append(['Biến đổi theo chương', ' · '.join(f'{CH[k]}: {v}' for k, v in sorted(ch.items()))
                     if ch else 'Không đổi.'])
        table(rows, [2000, 7900], header=False, first_bold=True)
        table([['Đồ vật', 'Vị trí', 'Hình dáng / công dụng']] + [list(o) for o in d['objs']], [3700, 2400, 3800])
end_section(False)

H1('10. Cửa và khóa theo chương')
P('“Mở” là đi qua được trong chương đó nếu đã tới nơi. “Mở*” là chương đầu tiên đi được theo map.json (vòng nến tương ứng có thể thắp ở cuối chương trước hoặc trong chính chương, xem cột Điều kiện). '
  '“Sập” là cửa đóng lại khi thắp vòng 5 và mở lại sau khi rải thuốc. Số đứng trước tên là số phòng trên mặt bằng.')
locked = sorted((l for l in L if changes_state(l)), key=lambda l: (l.get('chapter_opens', 0), l['id']))
rows = [['Mã', 'Từ', 'Đến', 'Loại', 'Điều kiện'] + CH]
for l in locked:
    rows.append([l['id'], name(l['from']), name(l['to']), TYPE.get(l['type'], l['type']), condition(l)]
                + [state(l, c) for c in range(6)])
fills = {(i, j): ('E2EFD9' if str(v).startswith('Mở') else 'F4DDD8')
         for i, row in enumerate(rows) if i for j, v in enumerate(row) if j >= 5}
table(rows, [700, 3200, 3200, 1600, 5300] + [1200] * 6, size=16, fills=fills)
H2('Lối luôn mở từ đầu')
free = [l for l in L if not changes_state(l)]
table([['Mã', 'Từ', 'Đến', 'Loại']] +
      [[l['id'], name(l['from']), name(l['to']), TYPE.get(l['type'], l['type'])] for l in free],
      [900, 6200, 6200, 3000], size=16)
P('“Mở từ đầu” chỉ nói về bản thân lối đó; người chơi vẫn cần đi tới được hai đầu.')
end_section(True)

H1('11. Kẻ săn và vùng đuổi')
step_ch = {s['id']: s['chapter'] for s in STEPS}
table([['Đoạn đuổi', 'Chương', 'Phòng chính']] +
      [[c['name'], CH[step_ch[c['step']]], ', '.join(name(x) for x in c['rooms'])] for c in M['chases']],
      [3000, 1100, 5800])
P('Mỗi vùng đuổi cần ít nhất hai lối thoát và chỗ nấp cách nhau đủ xa. Tốc độ, tầm phát hiện lấy theo '
  'toi-uu-gameplay.docx và cần đo lại: số đó tính cho nhà dài 16 m.')

H1('12. Điểm cần xác nhận')
for t in [
    'Cổng Hậu (g_back_m) không có lối sang Ngõ Hậu Tây (g_back_w), dù công năng ghi “then giữa ngõ hậu”; rooms-draft.json có lối này, map.json thì không. Người thiết kế bản đồ cần xác nhận là cố ý.',
    'Chum nhuộm ở Nhà Nhuộm: bản đồ và cốt truyện gọi là chum nhuộm huyết dụ, trong khi quy tắc hình ảnh giữ mã #5E1017 riêng cho áo Quỷ Trùng. Đề xuất: nước nhuộm sẫm ngả đen.',
    'Gầu giếng “đầy nước đỏ” (cốt truyện bản 3) cũng không được dùng mã huyết dụ.',
    'Cốt truyện bản 3 cho lối đóng lại sau lưng ở bốn chỗ: giàn mướp đổ (Mở đầu), sàn Gác Rơm sụt, thang Gác Kho Thóc đổ, thang xuống Huyệt gãy. map.json không mô hình các chỗ này (thang và cửa sập vẫn đi hai chiều). Cần chốt một phía.',
    'Cốt truyện Chương 2 nói cửa hiên Chái Đông bị chú giữ chốt ngoài; map.json cho gỡ then từ trong là ra được Hiên Đông.',
    'Thời lượng, độ khó tìm đường, tầm nhìn và va chạm với đồ đặt trong phòng chưa được chơi thử.',
    'Vị trí đồ vật trong phòng chỉ mô tả theo hướng; chưa có tọa độ và chưa kiểm tra có chắn cửa trong greybox.']:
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
out = os.path.join(HERE, 'thiet-ke-can-nha-v2.docx')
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
        assert z.read(f'word/media/img{i}.png') == open(os.path.join(ROOT, f), 'rb').read(), f
    blips = document.count('<a:blip ')
    assert blips == len(media)
print(f'OK {out}: {os.path.getsize(out)} bytes, {len(R)} không gian, {len(media)} ảnh, '
      f'{len(locked)} lối đổi trạng thái, {len(free)} lối luôn mở')

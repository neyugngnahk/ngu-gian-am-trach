#!/usr/bin/env python3
"""Dựng kich-ban.docx từ kich-ban.md (giữ kiểu chữ của file docx hiện có). Chạy: python build_docx.py"""
import os, re, struct, zipfile
from xml.sax.saxutils import escape
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'kich-ban.docx')
with zipfile.ZipFile(OUT) as z:
    KEEP = {n: z.read(n) for n in z.namelist() if not n.startswith('word/media/')}
W = 9638  # bề rộng phần chữ, đơn vị twip
images = []

def runs(text, bold=False):
    out = []
    for i, part in enumerate(text.split('**')):
        if part:
            b = '<w:rPr><w:b/></w:rPr>' if bold or i % 2 else ''
            out.append(f'<w:r>{b}<w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return ''.join(out)

def para(text, style=None, bold=False, page_break=False):
    pr = (f'<w:pStyle w:val="{style}"/>' if style else '') + ('<w:pageBreakBefore/>' if page_break else '')
    return f'<w:p>{f"<w:pPr>{pr}</w:pPr>" if pr else ""}{runs(text, bold)}</w:p>'

def picture(path):
    data = open(path, 'rb').read()
    w, h = struct.unpack('>II', data[16:24])
    cx = W * 635; cy = cx * h // w
    n = len(images) + 1
    images.append((f'rIdImg{n}', f'media/image{n}.png', data))
    return (f'<w:p><w:r><w:drawing><wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Hình {n}"/>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="{n}" name="image{n}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="rIdImg{n}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')

def table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    del cells[1]  # dòng gạch ngăn đầu bảng
    xml = '<w:tbl><w:tblPr><w:tblStyle w:val="Grid"/><w:tblW w:w="5000" w:type="pct"/></w:tblPr><w:tblGrid>'
    xml += f'<w:gridCol w:w="{W // len(cells[0])}"/>' * len(cells[0]) + '</w:tblGrid>'
    for i, row in enumerate(cells):
        xml += '<w:tr>' + ''.join(f'<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/></w:tcPr>{para(c, "Cell", i == 0)}</w:tc>' for c in row) + '</w:tr>'
    return xml + '</w:tbl>'

lines = open(os.path.join(HERE, 'kich-ban.md'), encoding='utf-8').read().split('\n')
body, i, appendix = [], 0, False
while i < len(lines):
    line = lines[i].rstrip()
    if line.startswith('|'):
        j = i
        while j < len(lines) and lines[j].startswith('|'): j += 1
        body.append(table(lines[i:j])); i = j; continue
    image = re.match(r'!\[[^\]]*\]\(([^)]+)\)', line)
    if image: body.append(picture(os.path.join(HERE, image.group(1))))
    elif line.startswith('### '): body.append(para(line[4:], 'Heading2'))
    elif line.startswith('## '):
        first = 'Phụ lục' in line and not appendix
        appendix = appendix or first
        body.append(para(line[3:], 'Heading1', page_break=first))
    elif line.startswith('# '): body.append(para(line[2:], 'Title'))
    elif line.startswith('- '): body.append(para(line[2:], 'ListBullet'))
    elif line: body.append(para(line))
    i += 1

doc = KEEP['word/document.xml'].decode('utf-8')
head, sect = doc[:doc.index('<w:body>') + 8], doc[doc.index('<w:sectPr'):]
KEEP['word/document.xml'] = (head + ''.join(body) + sect).encode('utf-8')
rels = re.sub(r'<Relationship Id="rIdImg\d+"[^>]*/>', '', KEEP['word/_rels/document.xml.rels'].decode('utf-8'))
add = ''.join(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{t}"/>' for rid, t, _ in images)
KEEP['word/_rels/document.xml.rels'] = rels.replace('</Relationships>', add + '</Relationships>').encode('utf-8')
types = KEEP['[Content_Types].xml'].decode('utf-8')
if 'Extension="png"' not in types:
    types = types.replace('</Types>', '<Default Extension="png" ContentType="image/png"/></Types>')
KEEP['[Content_Types].xml'] = types.encode('utf-8')
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, data in KEEP.items(): z.writestr(name, data)
    for _, t, data in images: z.writestr('word/' + t, data)
import xml.dom.minidom
for name, data in KEEP.items():
    if name.endswith(('.xml', '.rels')): xml.dom.minidom.parseString(data)
print(f'đã dựng {OUT}: {len(body)} khối, {len(images)} hình')

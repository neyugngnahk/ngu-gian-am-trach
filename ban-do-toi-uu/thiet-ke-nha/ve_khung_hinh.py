# -*- coding: utf-8 -*-
"""Vẽ tranh phác khung hình mẫu và trang giao diện vào khung-hinh/. build.py gọi ve() và ui()."""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'khung-hinh')
W, H = 960, 540
MOON, NIGHT, WOOD, BLACK = '#7F95AB', '#2A3642', '#2F2117', '#0E0B0A'
LAMP, EMBER, DU, CHAM, MOSS, BRICK = '#E0903E', '#B4521F', '#4E0F2E', '#2E3F66', '#4E5645', '#6A3528'


def font(n):
    return ImageFont.truetype('C:/Windows/Fonts/arial.ttf', n)


def canvas(bg):
    img = Image.new('RGB', (W, H), bg)
    return img, ImageDraw.Draw(img)


def glow(img, x, y, r, color, a=170):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).ellipse((x - r, y - r, x + r, y + r), fill=a)
    img.paste(Image.new('RGB', (W, H), color), (0, 0), m.filter(ImageFilter.GaussianBlur(r / 2)))


def person(d, x, foot, h, color=BLACK):
    d.ellipse((x - h * .09, foot - h, x + h * .09, foot - h * .82), fill=color)
    d.polygon([(x - h * .15, foot - h * .8), (x + h * .15, foot - h * .8), (x + h * .1, foot), (x - h * .1, foot)], fill=color)


def roof(d, x0, x1, y, color=BLACK):
    d.polygon([(x0 - 50, y), (x0 + 60, y - 90), (x1 - 60, y - 90), (x1 + 50, y)], fill=color)


def columns(d, n, top, bottom, color=BLACK, w=34):
    for i in range(n):
        x = 40 + i * (W - 80) / (n - 1)
        d.rectangle((x - w / 2, top, x + w / 2, bottom), fill=color)


def truoc():
    img, d = canvas(NIGHT)
    glow(img, 760, 80, 90, MOON)
    d = ImageDraw.Draw(img)
    roof(d, 230, 730, 250)
    d.rectangle((230, 250, 730, 340), fill=WOOD)
    d.rectangle((0, 340, W, H), fill='#1C2026')
    d.ellipse((380, 390, 580, 450), fill='#8E8879', outline=BLACK, width=8)
    d.ellipse((400, 402, 560, 438), fill=BLACK)
    glow(img, 700, 420, 25, '#C0391B', 220)
    person(ImageDraw.Draw(img), 260, 500, 200)
    return img


def loi():
    img, d = canvas('#160F0B')
    glow(img, 520, 420, 150, EMBER, 220)
    d = ImageDraw.Draw(img)
    d.rectangle((420, 430, 620, 470), fill='#7C251C')
    d.rectangle((310, 0, 360, H), fill=WOOD)
    d.rectangle((760, 0, W, H), fill=BLACK)
    d.rectangle((0, 0, 110, H), fill=BLACK)
    d.rectangle((110, 0, 760, 60), fill=WOOD)
    return img


def sau():
    img, d = canvas('#33465A')
    glow(img, 480, 110, 130, MOON, 230)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 420, W, H), fill='#1E2620')
    d.polygon([(440, 430), (465, 160), (505, 165), (535, 430)], fill=BLACK)
    for x, y in ((360, 190), (600, 160), (420, 110), (560, 100)):
        d.line((485, 230, x, y), fill=BLACK, width=18)
    glow(img, 590, 215, 12, '#E8EEF4', 255)
    return img


def tay():
    img, d = canvas('#1A2019')
    for i in range(6):
        for x, s in ((90 + i * 55, 1 - i * .11), (870 - i * 55, 1 - i * .11)):
            d.ellipse((x - 80 * s, 480 - i * 30 - 150 * s, x + 80 * s, 480 - i * 30), fill=MOSS, outline=BLACK, width=4)
    d.rectangle((420, 130, 540, 300), fill=WOOD)
    glow(img, 480, 200, 70, LAMP, 120)
    ImageDraw.Draw(img).rectangle((425, 196, 535, 206), fill=LAMP)
    return img


def dong():
    img, d = canvas('#151A26')
    glow(img, 480, 400, 170, LAMP, 150)
    d = ImageDraw.Draw(img)
    for i, x in enumerate((60, 250, 620, 800)):
        d.rectangle((x, 30, x + 150, 440 - i % 2 * 20), fill=CHAM, outline=BLACK, width=3)
    d.rectangle((405, 40, 565, 430), fill='#5A5650')
    person(d, 450, 430, 260, '#24221F')
    person(d, 525, 430, 210, '#3A3632')
    for x in (300, 340):
        d.ellipse((x, 470, x + 26, 488), fill='#CFC6B4')
        d.rectangle((x + 4, 444, x + 22, 476), fill=BLACK)
    return img


def cap_doi():
    img, d = canvas(BLACK)
    for half, (wall, floor, light, label) in enumerate((('#6B4A2A', BRICK, '#E69C44', '1906'), ('#343B42', '#2B201C', MOON, '2026'))):
        x = half * W // 2
        d.rectangle((x, 0, x + 478, 380), fill=wall)
        d.rectangle((x, 380, x + 478, H), fill=floor)
        d.rectangle((x + 150, 90, x + 330, 380), fill=WOOD)
        d.rectangle((x + 190, 300, x + 290, 390), fill='#4A3524')
        d.text((x + 20, 20), label, font=font(34), fill='#EDE6D6')
        if half:
            for a in ((160, 100, 190, 200), (380, 0, 350, 150), (60, 380, 140, 420)):
                d.line((x + a[0], a[1], x + a[2], a[3]), fill=BLACK, width=5)
        glow(img, x + 90, 250, 60, light, 160)
        d = ImageDraw.Draw(img)
    return img


def nghich_tran():
    img, d = canvas('#140B08')
    glow(img, 180, 440, 130, LAMP, 190)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 430), (W, 500), (W, H), (0, H)], fill=WOOD)
    columns(d, 4, 0, 470, '#1A110C', 46)
    d.polygon([(520, 470), (545, 200), (610, 80), (690, 110), (700, 250), (760, 470)], fill=DU)
    d.ellipse((600, 50, 670, 125), fill='#3A332B')
    for x in (470, 790):
        d.line((620, 210, x, 380), fill=DU, width=26)
    for i in range(5):
        x = 90 + i * 45
        d.rectangle((x, 455 + i * 2, x + 8, 480 + i * 2), fill='#D9C27A')
        glow(img, x + 4, 448 + i * 2, 10, LAMP, 230)
    person(ImageDraw.Draw(img), 300, 480, 190)
    return img


def sau_vong_5():
    img, d = canvas('#171210')
    glow(img, 480, 60, 160, LAMP, 170)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 0), (330, 0), (400, 130), (250, 170), (0, 150)], fill=WOOD)
    d.polygon([(W, 0), (640, 0), (560, 120), (720, 190), (W, 160)], fill=WOOD)
    rnd = random.Random(5)
    for i in range(7):
        x, y = 260 + i * 62, 500 - i * 52
        d.rounded_rectangle((x, y, x + 110, y + 26), 12, fill='#4A3524', outline=BLACK, width=3)
        d.line((x + 55, y + 26, x + rnd.randint(-40, 120), H), fill='#3A2A1C', width=14)
    person(d, 500, 344, 130)
    return img


def rang_dong():
    img, d = canvas('#C9B8A8')
    glow(img, 480, 330, 190, '#F6D9A8', 255)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 360, W, H), fill='#7A6A5C')
    d.polygon([(420, 360), (540, 360), (700, H), (260, H)], fill='#A89484')
    for x in (330, 600):
        d.rectangle((x, 170, x + 30, 380), fill=WOOD)
    d.polygon([(300, 180), (480, 100), (660, 180)], fill='#5E3A2B')
    person(d, 480, 450, 170, '#4F5B45')
    person(d, 160, 440, 190, '#8FA9BF')
    d.ellipse((720, 420, 850, 460), fill='#8E8879')
    person(d, 800, 470, 110, '#17161A')
    return img


FRAMES = [
    ('truoc', truoc, 'Khu Trước: sau cổng nhìn Bắc, giếng giữa khung, mái Gian Thờ đen, tàn hương đỏ'),
    ('loi', loi, 'Lõi năm gian: cửa Chái Tây nhìn vào, than hồng thấp, cột cắt khung'),
    ('sau', sau, 'Khu Sau: cây đa cụt ngược sáng, chuông bạc lóe một điểm'),
    ('tay', tay, 'Khu Tây: giữa hai dãy vại nhìn khe vách, một vệt đèn ngang mặt'),
    ('dong', dong, 'Khu Đông: vải chàm, hai bóng người trên tấm vải, đôi chân trần'),
    ('cap', cap_doi, 'Cùng một góc: năm 1906 (ấm, lành) và năm 2026 (lạnh, nứt)'),
    ('nghich-tran', nghich_tran, 'Nghịch Trận vòng 5: Quỷ Trùng đứng thẳng, sàn nghiêng, mâm nến trượt'),
    ('sau-vong-5', sau_vong_5, 'Sau vòng 5: sàn vỡ, rễ cột đội thành bậc'),
    ('rang-dong', rang_dong, 'Rạng đông: đường thẳng ra cổng, bố đứng ở hiên, Khải ngồi bên giếng'),
]


def ve():
    os.makedirs(OUT, exist_ok=True)
    out = []
    for name, fn, cap in FRAMES:
        fn().save(os.path.join(OUT, name + '.png'))
        out.append((name + '.png', cap))
    return out


def ui():
    os.makedirs(OUT, exist_ok=True)
    img, d = canvas(NIGHT)
    # sổ tay
    d.rounded_rectangle((30, 40, 450, 500), 12, fill='#D8C9A3', outline=WOOD, width=8)
    for i, t in enumerate(('Bản đồ', 'Đồ vật', 'Chữ', 'Gợi ý')):
        d.rectangle((50 + i * 98, 55, 140 + i * 98, 90), outline=WOOD, width=3)
        d.text((95 + i * 98, 72), t, font=font(18), fill=WOOD, anchor='mm')
    for box in ((80, 130, 220, 250), (220, 170, 400, 250), (160, 250, 260, 400)):
        d.rectangle(box, outline='#4A3524', width=3)
    d.text((240, 455), 'Vòng 1: bát muối', font=font(22), fill=WOOD, anchor='mm')
    # menu
    for i, t in enumerate(('Chơi tiếp', 'Mức chơi: Thường', 'Đồ họa', 'Phụ đề', 'Gỡ kẹt')):
        d.text((720, 90 + i * 55), t, font=font(28), fill='#EDE6D6', anchor='mm')
    # phụ đề
    d.rectangle((480, 420, 930, 490), fill=BLACK)
    d.text((705, 455), '[gõ, bên trái, sau lưng]', font=font(24), fill='#EDE6D6', anchor='mm')
    img.save(os.path.join(OUT, 'giao-dien.png'))
    return 'giao-dien.png', 'Phác sổ tay, menu và phụ đề'

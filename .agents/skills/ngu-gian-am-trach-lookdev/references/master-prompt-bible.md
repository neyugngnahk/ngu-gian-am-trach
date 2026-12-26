# Bộ Chuẩn Lớp Phủ Lookdev & Master Prompt Bible — Ngũ Gian Âm Trạch

Tài liệu chuẩn hóa **lớp phủ bề mặt, chất liệu PBR và ánh sáng điện ảnh (Lookdev / Paint-over)** bám sát 100% cấu trúc 3D đã chốt của dự án **Ngũ Gian Âm Trạch** (`NguGianAmTrach_Architecture.blend` và `NguGianAmTrach_Characters.blend`).

Mục tiêu: Sử dụng **5 ảnh mẫu đã duyệt** trong thư mục [`assets/`](../assets/) làm **mỏ neo phong cách (Style Anchor)** kết hợp với **bộ Master Prompt bên dưới** để gen hoàn chỉnh đồng bộ toàn bộ **12 góc kiến trúc** và **14 nhân vật 3D**.

---

## 1. Hệ Gen Hình Ảnh Chung (Master Style DNA)

Mọi ảnh gen hoàn chỉnh cho nhà và nhân vật đều phải khóa cứng cùng một bộ DNA thị giác để ghép vào game không bị lệch tông:

| Thành phần | Quy chuẩn khóa cứng (Style Lock) |
|---|---|
| **Phong cách (Art Style)** | Tả thực điện ảnh kinh dị dân gian Bắc Bộ Việt Nam (**Unreal Engine 5 / Resident Evil 7 / Thần Trùng** lookdev). Không hoạt hình, không anime, không bóng nhựa 3D, không yếu tố fantasy phương Tây. |
| **Vật liệu nhà 2026** | Gỗ lim đen/nâu sẫm nứt chân chim (`#2F2117`–`#1A110C`), ngói mũi hài ẩm mốc vỡ hở rui mè tre (`#5E3A2B`), tường gạch trát vôi bong tróc ố rêu (`#8E8879` / `#4E5645`), gạch Bát Tràng đỏ 30 cm sứt mẻ đọng nước (`#6A3528`), sơn son thếp vàng bong tróc ám khói (`#7C251C` / `#B48D3C`), đồng cổ lên ten xanh (`#5B644B`). |
| **Vật liệu nhà 1906** *(khi chuyển dòng thời gian)* | Thay toàn bộ rêu mốc/bong tróc thành: gỗ lim mới thơm còn vết đục rõ, vôi trắng ngà sạch, ngói kín ám khói đèn vàng ấm, gạch lau bóng, giấy đỏ dán cửa, ánh đèn dầu lạc ấm (`#E69C44`). |
| **Công thức ánh sáng** | Tương phản lạnh – ấm đặc trưng: **Trăng bạc lạnh / mưa đêm** (`#7F95AB` / `#2A3642`) đối lập **ánh lửa đèn bão / nến thờ / than hồng** (`#E0903E` / `#F2C06B`). Hạt phim 35mm rất nhẹ, sương ẩm & khói hương mỏng. |
| **Phông nền nhân vật** | Studio Lookdev tối đồng nhất (`dark charcoal-slate moody studio void` với bóng đổ nền ẩm mờ), **XÓA SẠCH** nhân vật thừa bị cắt ở mép trái/phải và đường kẻ thước cam trong ảnh gốc `renders_characters/Solo_*.png`. |

### 5 Quy Tắc Bất Biến (Audit Rules — Không Được Vi Phạm Khi Gen)
1. **Đỏ huyết dụ (`#5E1017`) độc quyền:** Chỉ xuất hiện duy nhất trên áo dài mục rách của **Quỷ Trùng (Hào)**. Không dùng màu đỏ huyết dụ cho áo bất kỳ nhân vật nào khác.
2. **Bớt giọt nước đỏ sau gáy lệch trái:** Chỉ có trên 4 nhân vật: **Đặng Công Tín, Đặng Quốc Hưng, Đặng Nhật Minh, Đặng Thu Thảo**. (Lưu ý: Hào và Khải tuyệt đối KHÔNG có).
3. **Cặp song sinh & cha con cùng xương mặt:** **Hào** và **Tín** dùng chung cấu trúc khuôn mặt (chỉ khác sắc da, cân nặng, thần thái); **Hưng** và **Minh** dùng chung khuôn mặt xương và **lông mày rậm**.
4. **Bản sắc tâm linh Việt 1906:** Quỷ Trùng tuyệt đối **KHÔNG sừng, KHÔNG cánh, KHÔNG mặt quỷ phương Tây**. Thị Lụa tuyệt đối **KHÔNG mặc váy trắng kiểu ma rập khuôn** (phải giữ áo tứ thân nâu non, yếm sen, quần lĩnh đen).
5. **An toàn hình ảnh trẻ em:** **Đặng Thu Thảo** (8 tuổi) và **Mận** (16 tuổi) tuyệt đối **KHÔNG máu me, KHÔNG thương tích, KHÔNG thi thể hay cảnh bạo lực**.

---

## 2. Bộ 5 Ảnh Mẫu Đã Chốt & Kết Quả Kiểm Duyệt

| # | Hạng mục | Ảnh 3D Gốc (Greybox+) | Ảnh Lớp Phủ Mẫu (Lookdev) | Đánh giá & Lưu ý kỹ thuật |
|---|---|---|---|---|
| 1 | **Ngoại thất Sân Giếng** | `renders_v2/01_Exterior_SanGieng.png` | [`Lookdev_01_Exterior_SanGieng.jpg`](../assets/Lookdev_01_Exterior_SanGieng.jpg) | **10/10 — Chuẩn mẫu khóa.** Khớp 100% vị trí mái thủng, giếng đá ong, bể nước gáo dừa, bàn cúng đỏ, cây bưởi + thùng gỗ, chuồng trâu, rặng tre, cổng xích. |
| 2 | **FPS Gian Giữa (Cột Trấn)** | `renders_v2/09_FPS_GianGiua_CotTran.png` | [`Lookdev_02_FPS_GianGiua_CotTran.jpg`](../assets/Lookdev_02_FPS_GianGiua_CotTran.jpg) | **10/10 — Chuẩn mẫu khóa.** Khớp 100% góc nhìn FPS 1,65 m, Cột Trấn rỉ nhựa quấn chỉ đỏ, bàn thờ sơn son bong, đôi hạc đồng, chiêng, cửa nhìn sang Gian Tả & Gian Hữu, mép cửa sập. |
| 3 | **Đặng Nhật Minh (2026)** | `renders_characters/Solo_01_DangNhatMinh.png` | [`Lookdev_03_Char_DangNhatMinh.jpg`](../assets/Lookdev_03_Char_DangNhatMinh.jpg) | **10/10 — Chuẩn mẫu khóa.** Dáng gầy hơi khum đúng chuẩn (không anh hùng), mặt xương quầng mắt, lông mày rậm, áo khoác gió xanh rêu dính mưa, túi thổ cẩm & đèn bão tay trái chuẩn xác. |
| 4 | **Quỷ Trùng — Hào (Boss 2,30 m)** | `renders_characters/Solo_08_QuyTrung_Hao.png` | [`Lookdev_04_Char_QuyTrung_Hao.jpg`](../assets/Lookdev_04_Char_QuyTrung_Hao.jpg) | **9.5/10 — Chuẩn mẫu khóa.** Da vỏ gỗ lim nứt + đất huyệt, rễ xuyên ngực/vai, áo huyết dụ mục, nhẫn ngọc xanh + móng dài tay phải, xích sắt Tín bên trái, không sừng/cánh. *Lưu ý tinh chỉnh khi lên 3D final: làm liền mạch khớp vai/cổ tay bớt cảm giác khớp cầu blockout.* |
| 5 | **Thị Lụa — Mợ Hai (1906)** | `renders_characters/Solo_10_ThiLua_MoHai.png` | [`Lookdev_05_Char_ThiLua_MoHai.jpg`](../assets/Lookdev_05_Char_ThiLua_MoHai.jpg) | **9.5/10 — Chuẩn mẫu khóa.** Khuôn mặt trái xoan tái bệch, vết dây cổ, răng đen ẩn nhẹ, áo tứ thân nâu non + yếm sen + quần lĩnh đen chuẩn 1906, đầu ngón tay nhuộm đỏ móng lành. *Lưu ý tinh chỉnh final: xoay tay cầm chắc cán gương đồng ở lòng bàn tay trái và kéo tông da bàn chân lạnh đồng nhất với da mặt.* |

---

## 3. Quy Trình Gen Hoàn Chỉnh (Dùng Ngay Với Mọi Công Cụ AI / Pipeline)

### Cách A — Dùng Image-to-Image / Edit trực tiếp (Nano Banana / Gemini Image Edit / GPT Image / Flux Kontext)
1. **Ảnh đầu vào 1 (Structure Reference):** Nạp đúng file 3D gốc (`renders_v2/*.png` hoặc `renders_characters/Solo_*.png`).
2. **Ảnh đầu vào 2 (Style Reference):**
   - Với **nhà ngoại thất / toàn cảnh:** đính kèm `assets/Lookdev_01_Exterior_SanGieng.jpg`.
   - Với **nội thất FPS / hầm / gác mái:** đính kèm `assets/Lookdev_02_FPS_GianGiua_CotTran.jpg`.
   - Với **nhân vật người thường:** đính kèm `assets/Lookdev_03_Char_DangNhatMinh.jpg`.
   - Với **thực thể / hồn ma:** đính kèm `assets/Lookdev_04_Char_QuyTrung_Hao.jpg` hoặc `Lookdev_05_Char_ThiLua_MoHai.jpg`.
3. Dán **Master Style Prefix** + **Prompt riêng của gian/nhân vật** ở Phần 4 & Phần 5 bên dưới.

### Cách B — Dùng ComfyUI / Stable Diffusion XL / Flux + ControlNet (Để kiểm soát chặt tuyệt đối hoặc bake Texture)
- **ControlNet 1:** `Depth Anything V2` (weight `0.75–0.85`) từ ảnh render 3D gốc để khóa chiều sâu & góc camera.
- **ControlNet 2:** `Canny` hoặc `Lineart` (weight `0.35–0.45`) để khóa khung cửa, xà gỗ, dáng đứng.
- **IP-Adapter / Flux Redux:** Nạp ảnh `Lookdev_01`–`05` (weight `0.55–0.70`) để khóa đồng bộ màu gỗ, da, ánh sáng và độ nhiễu phim.
- **Denoising Strength (nếu dùng img2img):** `0.62–0.72` cho kiến trúc, `0.68–0.78` cho nhân vật (để thay hoàn toàn bề mặt blockout thành da/vải thật mà không lệch pose).

### Prefix Chung (Luôn Ghép Đầu Prompt)

**Prefix Nhà (Architecture Style Anchor):**
```text
Photorealistic Unreal Engine 5 Vietnamese folk horror game lookdev paint-over (Resident Evil 7 / Thần Trùng cinematic realism) for "Ngũ Gian Âm Trạch", strictly locked to the exact camera angle, perspective, and 3D geometry of the input greybox render. Authentic weathered 1906 Northern Vietnamese ironwood architecture abandoned until 2026: fissured dark ironwood (gỗ lim), damp peeling lime plaster with mold and water stains, aged Bat Trang terracotta tiles, oxidized antique bronze, cobwebs, realistic moisture and micro-imperfections. Filmic 35mm horror cinematography, subtle volumetric dust/mist, cold silvery-blue moonlight contrasting warm flickering candle/oil-lamp amber. ZERO HUD, ZERO crosshair, ZERO text, ZERO modern neon lights.
```

**Prefix Chuyển Thời Đại 1906 (Thêm vào cuối prompt nhà khi muốn gen bản quá khứ 1906):**
```text
TIMELINE 1906 VARIANT OVERRIDE: Replace all 2026 decay, peeling plaster, moss, cobwebs, and broken tiles with a lived-in 1906 Northern Vietnamese wealthy ancestral household at night — freshly carved dark fragrant ironwood beams, clean warm ivory lime-plastered walls, intact terracotta roof tiles darkened only by oil-lamp soot, polished red Bat Trang floor tiles, warm amber peanut-oil lamps (đèn dầu lạc) and red ritual paper seals on doors, oppressive wealthy silence.
```

**Prefix Nhân Vật (Character Style Anchor):**
```text
Photorealistic Unreal Engine 5 real-time character lookdev showcase (Resident Evil 7 / AAA Vietnamese folk horror realism) for "Ngũ Gian Âm Trạch", strictly preserving the exact full-body pose, silhouette, height proportions, costume layers, and prop placement of the featured 3D greybox character. FRAMING CLEANUP: Completely remove any cropped neighboring figures at the left/right edges and replace the grey height-chart background with a clean dark atmospheric charcoal-slate studio void with subtle damp floor shadows and faint mist (NO orange lines, NO text, NO UI). Authentic Vietnamese facial anatomy, realistic skin subsurface scattering, natural pores, weathered PBR fabric weaves, organic seams smoothly blended, cinematic dual lighting (cool silvery-blue moonlight rim + subtle warm practical bounce), 3:4 vertical portrait.
```

---

## 4. Master Prompts Cho Toàn Bộ 12 Góc Kiến Trúc (`renders_v2/`)

> **2 góc đã gen mẫu xong:** `01` (Sân Giếng) và `09` (Gian Giữa). Dưới đây là prompt hoàn chỉnh cho **cả 12 góc** để bạn gen đồng bộ 100%.

### 01. Ngoại thất Sân Giếng — `renders_v2/01_Exterior_SanGieng.png` *(ĐÃ CÓ MẪU: `Lookdev_01_Exterior_SanGieng.jpg`)*
```text
[Architecture Style Anchor] Rainy 2026 night exterior of the 5-bay Northern Vietnamese ancestral house courtyard (Sân Giếng). Wet mossy ngói mũi hài terracotta roof with jagged broken opening exposing rotting bamboo rafters; damp peeling lime-plaster perimeter walls exposing antique bricks; dark ironwood veranda columns on blue-stone plinths with dim amber glow leaking from far-left doorway; cracked rain-slicked Bat Trang courtyard tiles with puddles reflecting moonlight; mossy circular laterite well (giếng đá ong) with rotting wooden lever and bucket at front-left; lime rainwater cistern with crooked wooden lid and coconut dipper at far-left; low bamboo offering table draped in damp crimson cloth with glowing incense bowl and flickering ritual candle in center courtyard; old wet pomelo tree with fallen yellowing fruit and nailed wooden crate catching moonlight at right-center; dense rain-soaked bamboo grove, half-collapsed thatch buffalo shed, and chained dark timber courtyard gate on right. Overcast stormy night sky with fine drizzle streaks.
```

### 02. Mặt Bằng 5 Gian Cắt Ngang — `renders_v2/02_Floorplan_Clean_5Gian.png`
```text
[Architecture Style Anchor] High-angle orthographic/isometric architectural cutaway diorama of the entire 5-bay Northern Vietnamese house floorplan (Chái Tây kitchen -> Gian Tả apothecary -> Gian Giữa ancestral shrine with off-center dark Cột Trấn -> Gian Hữu dark confinement room with folding screens -> Chái Đông bridal weaving room, plus front veranda and wet courtyard). Preserve exact walls, doors, thresholds, and all 45 greybox props converted into realistic weathered wood, clay jars, apothecary drawers, flaking red-gold lacquer altars, loom, bamboo beds, and wet Bat Trang tiles. Dramatic top-down moody theatrical horror lighting: cold silvery moonlight across courtyard and Gian Hữu, warm localized amber pools from kitchen hearth, medicine stove, and central altar candles. Photorealistic architectural miniature/game-level cutaway render.
```

### 03. Toàn Cảnh Tầng Mái: Gác Mái & Gác Xép — `renders_v2/03_Attic_GacMai_GacXep_Top.png`
```text
[Architecture Style Anchor] Elevated top-down architectural lookdev view of the +3.60m attic level showing the dark ironwood beam walkway (Gác Mái Gỗ Lim, two narrow 34cm beams spanning from Gian Hữu to Chái Tây over open rafters and rotting floor slats) and the enclosed sloped-roof loft (Gác Xép above Chái Đông packed with dusty dowry wooden trunks, bamboo carrying pole, rotting conical hats, cobwebs). Subtle shafts of cold silvery-blue moonlight slicing through broken roof tiles onto dusty beams, illuminating faint 1996 survival traces (torn blue plaid cloth scrap, old AA batteries, dried dark smudge, tally scratches carved into ironwood). Dusty, claustrophobic, hyper-realistic dark timber detail.
```

### 04. FPS Gác Mái Gỗ Lim — `renders_v2/04_FPS_Attic_GacMai.png`
```text
[Architecture Style Anchor] First-person horror viewpoint balancing high on narrow aged dark ironwood beams (xà gỗ lim rộng 34cm) running along the dark attic void beneath pitched terracotta roof tiles and decaying bamboo rafters. Heavy thick cobwebs, thick dust coating the rough-hewn timber, splintered rotting floorboards and narrow vertical gaps peering down into the dim rooms below; brass wind chimes hanging near the truss; subtle 1996 traces of Đặng Quốc Hưng on the beam (faded blue plaid fabric snag, corroded old batteries, faint carved tally marks). Piercing volumetric shafts of cold silver moonlight pouring through broken roof tiles across swirling dust motes, deep terrifying abyss below.
```

### 04b. FPS Gác Xép (Trên Chái Đông) — `renders_v2/04b_FPS_GacXep.png`
```text
[Architecture Style Anchor] First-person cramped horror viewpoint inside the low sloped-roof bridal storage loft (Gác Xép, barely tall enough to stand at ridge). Thick layers of decades-old grey dust and heavy cobwebs draped across low dark rafters; weathered lacquered wooden dowry chests (hòm gỗ hồi môn của Thị Lụa), rotting bamboo carrying pole (quang gánh), crumbling traditional nón quai thao flat palm hat, tarnished butterfly key resting on a dark ceiling beam. A focused ghostly shaft of pale reflected moonlight angling upward from the downstairs bronze mirror directly onto the central wooden dowry trunk, making dust motes sparkle eerily in the suffocating silence.
```

### 05. FPS Chái Tây — Bếp & Kho — `renders_v2/05_FPS_ChaiTay_Bep.png`
```text
[Architecture Style Anchor] First-person horror viewpoint inside the cramped, low, soot-blackened Northern Vietnamese traditional kitchen & pantry (Chái Tây). Low unadorned rafters heavily coated in decades of black woodsmoke soot; traditional clay three-legged wood stove (bếp củi ba ông đầu rau) with soot-blackened bronze pot and thick grey wood ash faintly glowing with dying red embers; rows of dark damp glazed terracotta jars (chum sành đựng gạo mốc & vại dưa) on rickety bamboo shelves; heavy weathered timber floor trapdoor with rusted iron ring leading down to Hầm Bếp; faint cold smoke-vent shaft from above colliding with warm eerie orange ember glow from the stove. Smell-you-can-see damp ash, moldy rice dust, claustrophobic servant quarters atmosphere.
```

### 06. FPS Chái Đông — Buồng Thêu (Buồng Cưới Bỏ Dở) — `renders_v2/06_FPS_ChaiDong_BuongTheu.png`
```text
[Architecture Style Anchor] First-person horror viewpoint inside an abandoned 1906 Vietnamese bridal weaving bedroom (Chái Đông — Buồng Thêu): unsettlingly soft, fabric-heavy, eerily beautiful yet decaying. Traditional wooden handloom (khung cửi gỗ) still strung with dusty faded crimson-and-ivory silk threads; weathered antique wooden canopy bed with draped tattered yellowed mosquito netting and faded embroidered pillows; carved wooden vanity table with tarnished round antique bronze mirror and lacquer makeup box; wooden ladder leaning toward the attic hatch to Gác Xép; cold silvery moonlight slicing in dramatic parallel stripes through wooden turned-spindle window shutters (cửa chớp song tiện), casting prison-like bars of light across the unlit peanut-oil lamp and dusty fabrics.
```

### 07. FPS Gian Tả — Phòng Tiếp Khách & Sắc Thuốc — `renders_v2/07_FPS_GianTa_PhongThuoc.png`
```text
[Architecture Style Anchor] First-person horror viewpoint inside the scholarly 1906 traditional herbalist & guest chamber (Gian Tả — Ông Đồ Cẩn's room). Tall dark weathered ironwood Chinese-medicine apothecary cabinet (tủ thuốc Bắc) with dozens of small worn drawers, tarnished brass ring pulls, and faded calligraphic herb labels; dark timber worktable with brass balance scale (cân tiểu ly), dried medicinal roots, ceramic mortar, and clay herbal decoction pot (ấm sắc thuốc bằng đất) sitting over a small glowing charcoal brazier; folded weathered paper prescriptions and calligraphy scrolls on water-stained lime walls. Warm dim crimson-orange glow from the medicine charcoal stove paired with faint eerie greenish-pale ambient shimmer near the brass scale and cold moonlight seeping through doorway seams.
```

### 08. FPS Gian Hữu — Buồng Giam — `renders_v2/08_FPS_GianHuu_BuongGiam.png`
```text
[Architecture Style Anchor] First-person horror viewpoint inside the sparse, cold, oppressive confinement chamber (Gian Hữu — where Đặng Công Tín was chained). Deliberately bare damp floor and water-stained lime walls with subtle desperate nail-scratch markings carved low near the wall; low weathered bamboo cot (chõng tre) with rusted iron ankle shackle chain bolted to a dark timber post; three tall traditional wooden-framed silk folding screens (bình phong gỗ) casting eerie elongated shadows; cracked silvered mirror propped on a wooden stool; five tarnished brass candlestick holders arranged for a shadow ritual; heavy wooden ceiling fold-down attic ladder visible overhead. Stark high-contrast horror lighting — deep impenetrable shadows carved by warm flickering ritual candles and cold moonlight catching the dusty screens.
```

### 09. FPS Gian Giữa — Gian Thờ & Cột Trấn — `renders_v2/09_FPS_GianGiua_CotTran.png` *(ĐÃ CÓ MẪU: `Lookdev_02_FPS_GianGiua_CotTran.jpg`)*
```text
[Architecture Style Anchor] First-person horror viewpoint inside the tall, solemn central ancestral shrine (Gian Giữa), its symmetry violently broken by the massive pitch-dark off-center Cột Trấn sealing pillar (Ø 48cm) standing on a damp chiseled blue-stone plinth, fissured with dark weeping resin and bound tightly with frayed cinnabar-soaked red ritual cords and faded talisman bands. Behind it: two-tier carved Vietnamese ancestral altar in flaking vermilion lacquer and tarnished gold leaf (sơn son thếp vàng bong tróc), three plain wooden ancestral tablets (bài vị), ash-filled antique bronze incense burner with flickering ritual candles; flanked by oxidized verdigris bronze cranes standing on tortoises; hanging antique bronze gong on left foreground; left doorway revealing Gian Tả apothecary drawers; right doorway revealing Gian Hữu folding screen and attic ladder in cold silvery-blue moonlight; edge of iron-hinged wooden floor hatch (cửa sập Huyết Huyệt) catching moonlight at bottom foreground.
```

### 10. Mặt Cắt Hai Tầng Hầm: Hầm Bếp & Huyết Huyệt — `renders_v2/10_Basements_Cutaway.png`
```text
[Architecture Style Anchor] Atmospheric horror cutaway lookdev of the two completely separated subterranean basements (-2.80m) beneath the house. LEFT — Hầm Bếp (beneath Chái Tây): damp vaulted low brick cellar with packed mud floor, seeping groundwater sheen, rickety bamboo shelves holding pickled earthen jars, ceramic bowl of crimson cinnabar-soaked red thread, cracked stone mortar pierced by creeping dark roots from the east wall, steep damp 7-step wooden ladder. RIGHT — Huyết Huyệt (beneath Gian Giữa): terrifying dark red-earth burial pit lined with rotting ironwood shoring planks; the colossal buried base of the Cột Trấn bursting with blood-vessel-like gnarled wet ironwood roots choking the walls and ceiling; in the center sits a heavy ironwood coffin whose nailed lid has been pried jaggedly open from the inside, half-draped with shredded rotting blood-maroon cloth (#5E1017) and an unmarked wooden ancestral tablet resting atop; five dirt plots around the coffin each driven with a rusted iron ritual spike. Illuminated solely by oppressive warm storm-lantern glow carving out wet red mud, roots, and pitch-black soil.
```

### 11. Bộ Mẫu Kiến Trúc Modular PBR — `renders_v2/11_Modular_Kit.png`
```text
[Architecture Style Anchor] Clean studio PBR asset showcase sheet preserving the exact layout of the 3D Modular Kit render: 3 sizes of weathered dark ironwood pillars on chiseled blue-stone plinths, traditional chồng rường carved timber truss, mortise-and-tenon beam, 3 timber partition panels (intact, damaged/holed, deep claw-scratched), carved wooden cửa bức bàn folding door panel, terracotta ngói mũi hài roof tile clusters (intact mossy & shattered broken), and aged Bat Trang red floor tiles (intact & cracked). Even neutral-cool lookdev studio lighting with soft directional rim to clearly display crisp woodgrain, moss, peeling lime, rusted iron hinges, and PBR roughness variation.
```

---

## 5. Master Prompts Cho Toàn Bộ 14 Nhân Vật (`renders_characters/Solo_*.png`)

> **3 nhân vật đã gen mẫu xong:** `01` (Đặng Nhật Minh), `08` (Quỷ Trùng — Hào), `10` (Thị Lụa). Dưới đây là prompt chi tiết cho **tất cả 14 nhân vật**, giữ khóa HEX màu, chiều cao, khuôn mặt và 5 quy tắc bất biến.

### 01. Đặng Nhật Minh (29t, 2026 — 1,72 m) — `Solo_01_DangNhatMinh.png` *(ĐÃ CÓ MẪU: `Lookdev_03_Char_DangNhatMinh.jpg`)*
```text
[Character Style Anchor] Đặng Nhật Minh (29-year-old Northern Vietnamese male protagonist, 2026). Lean, slightly hunched ordinary build (NEVER muscular or heroic). Bony tired Vietnamese face, prominent dark sleepless under-eye circles, distinctive thick dark eyebrows (same facial bone structure as his father Đặng Quốc Hưng), calm skeptical tense expression, short tousled rain-damp black hair clinging to forehead. Open damp olive-moss windbreaker jacket (#4A5A45) with crinkled nylon fabric and wet shoulders, worn heather-grey cotton t-shirt (#8C8C88), dark olive-brown khaki trousers (#4B4436) with knee creases and dried mud splatters near cuffs, heavily mud-splattered dark grey sneakers (#3C3A36). Left hand holding a weathered matte-black metal kerosene storm lantern glowing with warm amber flame illuminating his sleeve and left side; crossbody handwoven Vietnamese brocade cloth bag (túi vải thổ cẩm, muted earthy terracotta-brown geometric weave) slung across chest to right hip. (Lore note: red teardrop birthmark sits on left nape behind collar, not visible from front).
```

### 02. Đặng Văn Khải (54t, 2026 — 1,70 m) — `Solo_02_DangVanKhai.png`
```text
[Character Style Anchor] Đặng Văn Khải (54-year-old Northern Vietnamese clan caretaker/antagonist, 2026). Solid, stocky boxy build standing unnaturally rigid yet with a slight tired hunch in his upper back. Square weathered Vietnamese face, neatly parted salt-and-pepper hair (#8D8D92), heavy dark eye bags, noticeably bloodshot exhausted eyes from chronic insomnia, stern tightly suppressed expression (NEVER cartoonish evil grin or villainous smirk — deeply haunted and controlled). Crisp ivory buttoned-up collared shirt (#E8E2D0) peeking tightly at his throat beneath a formal black Vietnamese silk áo the (#141414) with subtle dried crimson ritual candle-wax drips crusted along the lower hem edge; dark tailored trousers (#1B1B1E) and dark worn leather sandals. Right hand held slightly forward turning a heavy antique brass keyring (chùm chìa khóa đồng #A07A2C). NO birthmark, NO blood-maroon garments.
```

### 03. Đặng Văn Thọ — Ông Nội (88t — 1,55 m) — `Solo_03_DangVanTho_OngNoi.png`
```text
[Character Style Anchor] Đặng Văn Thọ (88-year-old elderly Northern Vietnamese grandfather). Small frail question-mark silhouette, severely hunched and folded forward with age (1.55m). Deeply wrinkled gaunt Vietnamese elder face, short silver-white crew-cut hair (#CFCAC0), sparse wispy white beard, one noticeably cloudy cataract right eye, anxious guilt-ridden averted gaze (NEVER serene smiling kindly grandpa — burdened by decades of silent guilt). Antique round wire spectacles (#54504A) crudely repaired with white cotton thread tied at the temple hinge; faded worn earthy-brown traditional cotton bà ba tunic and trousers (#6B4A32) with a faded woven cotton towel draped over one shoulder, dark worn sandals. Both frail veined hands clutching a dented vintage rusted tin biscuit box (#8A8F94) tightly against his chest, with an old wooden-handled claw hammer tucked at his hip.
```

### 04. Đặng Quốc Hưng (28t, 1996 — 1,73 m) — `Solo_04_DangQuocHung.png`
```text
[Character Style Anchor] Đặng Quốc Hưng (28-year-old Northern Vietnamese father, 1996 timeline). Lean wiry build leaning slightly due to an injured left leg. EXACT SAME bony facial bone structure and thick dark eyebrows as his son Đặng Nhật Minh, but differentiated by a thin neat 1990s Vietnamese mustache, classic 1990s center-parted dark black hair (#181512), slightly warmer weathered skin, and a faint resilient reassuring half-smile despite fatigue. 1996-era pale blue-grey plaid button-up cotton shirt (#9DB7CC with #465D74 checks) neatly tucked with a thick worn dark leather belt (#2F2A26) into relaxed dusty khaki trousers (#8A7D5A), dusty 1990s dark rubber caged sandals (dép rọ). Right hand raised holding a chunky vintage 1990s black portable cassette voice recorder (máy ghi âm Walkman). Subtle warm vintage 1996 film lighting feel, clean dark studio void.
```

### 05. Đặng Thu Thảo (8t, 2026 — 1,22 m) — `Solo_05_DangThuThao.png`
```text
[Character Style Anchor] Đặng Thu Thảo (8-year-old Northern Vietnamese girl, 2026). Small, delicate, slightly frail child silhouette (1.22m), the ONLY warm comforting color accent of the 2026 cast. Sweet round slightly pale Vietnamese child face (gently tired from mild illness, completely clean and healthy — STRICTLY ZERO blood, ZERO bruises, ZERO injuries, ZERO horror grime!), shoulder-length dark brown bob hair (#3A2B22) clipped neatly on one side with a cute tiny orange tangerine hair clip. Cozy warm amber-orange hand-knit wool sweater (#E9A75A) over soft cream cotton home pants (#F3D9B1), an embroidered warm ochre-and-terracotta woven folk scarf wrapped gently around her neck covering her nape, light warm beige sandals. Slender silver bangle bracelet with a tiny silver bell (#D7DDE0) on her wrist; both small hands carefully holding a child's crayon paper drawing of the 5-bay house in front of her. Soft gentle warm lighting against clean dark studio void.
```

### 06. Đặng Công Tước — Cụ Tổ (52t, 1906 — 1,68 m) — `Solo_06_DangCongTuoc.png`
```text
[Character Style Anchor] Đặng Công Tước (52-year-old wealthy 1906 Northern Vietnamese feudal patriarch). Broad authoritative wide-base triangle silhouette standing rock-solid like a pillar, broad shoulders and full dignified belly. Stern square Vietnamese scholar-gentry face (mặt chữ điền), narrow calculating eyes, proud unbowed raised chin, traditional long grey-white three-tuft Vietnamese beard (râu ba chòm #BFB8A8). Traditional tightly wrapped black pleated turban (khăn xếp đen #111111); heavy opulent dark indigo woven brocade traditional 1906 áo dài ngũ thân (#1F2A4D, subtle geometric folk medallion weave — STRICTLY NO imperial dragon or royal court embroidery!) over loose off-white silk trousers (#E5DFD2) and traditional black cloth shoes (hài vải). Right hand firmly gripping a polished dark ebony walking cane (#3A2618); left hand cradling an antique thread-bound Sino-Vietnamese clan genealogy ledger (gia phả) at his hip.
```

### 07. Đặng Công Hào — Dạng Người (22t, 1906 — 1,71 m) — `Solo_07_DangCongHao.png`
```text
[Character Style Anchor] Đặng Công Hào (22-year-old spoiled 1906 eldest heir, human form — twin brother of Đặng Công Tín). Upright, well-fed, slightly fuller confident posture with chest puffed out and arrogant tilted-up chin. Handsome yet deeply unlikable Northern Vietnamese aristocratic young male face (MUST share identical underlying bone structure with Đặng Công Tín, but with healthy rosy-warm skin #D8A98A, fuller cheeks, subtle condescending smirk — NEVER ugly or monstrous!). Glossy wax-slicked black hair neatly tied in a traditional bun (#141414). Luxurious pale butter-cream silk 1906 traditional áo dài ngũ thân (áo the lụa mỡ gà #E6D7A8) with subtle refined sheen over ivory silk wide trousers (#EDE8DC) and black cloth shoes. Left hand resting behind his back; right hand raised slightly in an arrogant tapping gesture clearly displaying his antique celadon-green jade ring (#5F9E7D) and an unmistakably long, manicured pinky fingernail (móng út dài). NO birthmark.
```

### 08. Quỷ Trùng — Đặng Công Hào (Boss — 2,30 m) — `Solo_08_QuyTrung_Hao.png` *(ĐÃ CÓ MẪU: `Lookdev_04_Char_QuyTrung_Hao.jpg`)*
```text
[Character Style Anchor] Quỷ Trùng (2.30m main Vietnamese folk horror boss — corrupted corpse of Đặng Công Hào fused with ironwood roots and graveyard soil). Towering gaunt hunched silhouette with unnaturally elongated arms hanging past his knees. Desiccated deeply fissured dead ironwood-bark skin (#4A3526) packed with wet dark burial soil (#2B1D14) in vertical cracks; agonized gaunt Vietnamese face warped like splintered timber, hollow eye sockets with two faint smoldering crimson embers (#C4141B), matted wet black hair, earth-caked slack mouth. Gnarled damp dark ironwood roots bursting jaggedly out of his hollow split chest and jutting behind his shoulders. Open tattered mud-caked rotting 1906 Vietnamese áo dài ngũ thân in EXCLUSIVE deep dried-blood maroon (#5E1017) over gaunt soil-stained trousers, bare fissured feet. Right elongated hand unmistakably wearing the antique pale celadon jade ring (#5F9E7D) and long curved dirty pinky fingernail; heavy rusted forged-iron prison chain (#55585C) wrapped around his waist and trailing down his long left arm onto the wet floor. STRICTLY NO HORNS, NO WINGS, NO WESTERN DEMON ANATOMY. Blend shoulder/wrist bark joints organically.
```

### 09. Đặng Công Tín (22t, 1906 — 1,70 m) — `Solo_09_DangCongTin.png`
```text
[Character Style Anchor] Đặng Công Tín (22-year-old imprisoned twin brother of Đặng Công Hào, 1906). Severely emaciated fragile silhouette, asymmetric drooping left shoulder, slight limp on chained leg. EXACT SAME facial bone structure as Đặng Công Hào (identical twin!), but hollowed gaunt cheeks, pale sickly greenish-ash skin (#B9B7A8), sunken exhausted eyes, pale chapped lips, sorrowful downcast weary gaze, unkempt tangled loose black hair (#141414). Oversized ragged off-white handwoven 1906 cotton tunic (#D9D8D2) stained with cellar grime and slipping loosely off one gaunt shoulder, worn loose dusty cotton trousers (#B6B3A8), bare bruised feet with a heavy rusted forged-iron shackle cuff and broken chain link (#55585C) locked around his ankle leaving dark chafed marks. Left hand (left-handed!) slightly raised clutching a rusted iron coffin nail for carving clues; right arm tucked near chest in a fragile coughing posture. (Has red teardrop birthmark on left nape).
```

### 10. Thị Lụa — Mợ Hai (20t, 1906 — 1,58 m) — `Solo_10_ThiLua_MoHai.png` *(ĐÃ CÓ MẪU: `Lookdev_05_Char_ThiLua_MoHai.jpg`)*
```text
[Character Style Anchor] Thị Lụa / Mợ Hai (20-year-old 1906 tragic bride ghost). Slender elongated teardrop silhouette, eerie suspended upright stillness. Delicate classical oval Vietnamese face with haunting pale damp porcelain-ash skin (#E8EBE6), sorrowful lifeless dark eyes, pale slightly parted lips hinting subtly at traditional 1906 blackened teeth (răng đen), realistic dark bruised hemp-rope ligature mark around her slender neck (subtle bruised indentation, NOT bloody gore), extremely long straight damp jet-black hair cascading straight down past her waist toward the floor. Authentic 1906 Northern Vietnamese attire (STRICTLY NO generic white ghost dress!): weathered warm fawn-brown open four-panel áo tứ thân (#9A7355), faded lotus-pink silk yếm bodice (#E9B4A8) with fine neck tie cords, wide flowing glossy black Vietnamese silk-satin quần lĩnh đen trousers (#0D0D0F) pooling around pale bare feet (matching her cool pale skin tone). Pale delicate hands with completely intact unbroken fingernails and matte crimson textile-dye staining (#8E1C24) soaked into her fingertips; left hand naturally gripping the handle of a tarnished round antique bronze hand mirror (gương đồng cổ).
```

### 11. Mận (16t, 1906 — 1,50 m) — `Solo_11_Man.png`
```text
[Character Style Anchor] Mận (16-year-old 1906 Northern Vietnamese housemaid girl). Small, compact, timid posture hugging close to herself (1.50m). Gentle round youthful Vietnamese girl face with alert quiet eyes (completely clean, healthy and unharmed — STRICTLY ZERO blood, ZERO injuries, ZERO horror gore or corpse elements!). Dark black hair neatly coiled/wrapped around her head and secured with a distinct carved pale wood plum-blossom hairpin (trâm gỗ khắc hoa mận #C89B6A). Authentic rustic 1906 peasant attire: faded earthy-brown short cotton áo cánh (#8A5A3B) featuring a visible neatly hand-stitched cloth patch on the shoulder, simple matte black cotton wrap skirt (váy đụp đen #1A1A1A), clean dusty bare feet. Both hands holding a traditional woven bamboo rice-washing basket (rá vo gạo #E6DCC4) filled with raw white rice in front of her waist. Soft moody natural lighting in clean dark studio void.
```

### 12. Ông Đồ Cẩn — Lang Y (61t, 1906 — 1,65 m) — `Solo_12_OngDoCan.png`
```text
[Character Style Anchor] Ông Đồ Cẩn (61-year-old 1906 Northern Vietnamese traditional scholar-physician, spectral/spirit form). Tall, straight, dignified vertical silhouette with upright unbent spine (1.65m). Lean intellectual elder face with high forehead, pale faintly cool spectral skin (#C2B9AF), long flowing silver-white scholar beard (#DEDBD2), round antique brass-rimmed spectacles; subtle eerie spectral detail: thin crimson silk sealing thread (#B3202A) delicately stitched across his closed lips (symbolic and understated, NOT grotesque bloody close-up gore!). Traditional dark faded charcoal-indigo scholar turban (khăn đóng #232128) and weathered charcoal-plum long traditional áo dài thâm (#2E2B33) with sleeves neatly rolled slightly up the forearms over dark trousers and cloth shoes. Right hand raised in the classic three-finger traditional pulse-taking gesture; left hand carrying a worn dark wooden herbalist medicine chest tied with an earthy herbal-green cloth strap (#4F7A52).
```

### 13. Thầy Bày — Tà Sư (55t, 1906 — 1,78 m) — `Solo_13_ThayBay.png`
```text
[Character Style Anchor] Thầy Bày (55-year-old 1906 occult sorcerer — tallest living human character at 1.78m). Unnervingly tall, gaunt, pillar-thin silhouette. Completely bald weathered scalp, sharply hollowed sunken cheeks, sallow aged Vietnamese skin (#B8A592), wispy sparse goatee, deep dark eye sockets with cold, wide, unblinking intense gaze — realistic, chilling, dignified-yet-sinister (STRICTLY NO ethnic caricature or exaggerated cartoon tropes!). Heavily worn faded soot-black traditional ritual robe (áo tràng đen #101012 dusty grey #9A9C9F at edges) cinched at the waist with a ritual four-color woven sash (dây ngũ sắc noticeably MISSING RED, featuring eerie ghostly jade-green #3F8F63, pale yellow, indigo, white) with a spool of crimson ritual thread (#B3202A) hanging at his hip, woven straw ritual sandals (hài cỏ #8A7A58). Both gaunt hands raised slightly holding a cracked antique bronze ritual handbell and a weathered dark carved wooden fish clapper (mõ gỗ).
```

### 14. Lão Quản Gia (58t, 1906 — 1,62 m) — `Solo_14_LaoQuanGia.png`
```text
[Character Style Anchor] Lão Quản Gia (58-year-old 1906 ruthless estate steward). Short, stocky, hunched compact silhouette (1.62m) with unmistakably bow-legged stance (chân vòng kiềng — NEVER tall or muscular butcher build!). Leathery weathered cruel Vietnamese face, one prominently drooping half-closed left eyelid (một mắt sụp), thin cold sneering grimace, head subtly cocked tilting his right ear to eavesdrop, small tight thinning grey-black bun at the back of his head. Faded worn rustic brown short working jacket (áo nâu ngắn #6E4B30) tied with a dark cloth waist sash over cropped wide dark peasant trousers (quần ống què #2A2420) and weathered natural wooden clogs (guốc mộc #A9773F). Left arm raised high holding out a glowing warm amber oiled-paper bamboo lantern (#D99A35) at face level, casting eerie upward shadows across his drooping eye and sneer.
```

"""Batch 3 (Đợt 3 — Chương sau và ảnh tư liệu):
  10. Đặng Văn Thọ (Ông Nội) — 1.55 m (X = -4.50)
  11. Đặng Thu Thảo (8 tuổi) — 1.22 m (X = -2.55)
  12. Đặng Công Tước (Cụ Tổ) — 1.68 m (X = -1.55)
  13. Ông Đồ Cẩn (Lang y) — 1.65 m (X = +5.05)
  14. Thầy Bày (Tà sư) — 1.78 m (X = +6.05)
"""
import bpy
from mathutils import Vector
from char_core import (
    get_or_create_collection,
    clear_collection,
    make_skin_mat,
    make_cloth_mat,
)
from char_anatomy import (
    compute_skeleton,
    build_sculpted_head,
    build_torso_and_limbs,
    build_hair,
    build_beard,
)
from char_garments import (
    build_ao_baba,
    build_child_outfit,
    build_ao_dai_ngu_than,
    build_trousers,
    build_ao_trang_thay_bay,
)
from char_props import (
    prop_round_glasses,
    prop_tin_box_and_hammer,
    prop_silver_bracelet_and_drawing,
    prop_ebony_cane_and_genealogy,
    prop_do_can_medicine_gear,
    prop_thay_bay_ritual_gear,
)


def _create_char_root(col_name, root_name, x_pos):
    clear_collection(col_name)
    col = get_or_create_collection(col_name)
    root = bpy.data.objects.new(root_name, None)
    root.empty_display_type = "PLAIN_AXES"
    root.empty_display_size = 0.25
    root.location = Vector((x_pos, 0.0, 0.0))
    col.objects.link(root)
    return col, root


def build_dang_van_tho(x_pos=-4.50):
    """Đặng Văn Thọ / Ông Nội (88 tuổi — 1.55m):
    - Hình khối DẤU HỎI: nhỏ, gầy, còng gập lưng (hunch=0.70)
    - Tóc bạc cắt cua (#CFCAC0), râu thưa, MỘT MẮT ĐỤC (cloudy_right=True), KHÔNG thành cụ già hiền từ thanh thản!
    - Bộ bà ba nâu (#6B4A32), khăn vắt vai, kính gọng buộc chỉ (#54504A, tied_thread=True)
    - Hai tay ôm hộp bánh sắt đựng 5 cuộn băng (#8A8F94), búa đinh giắt hông
    """
    col, root = _create_char_root("03_DangVanTho_OngNoi", "CHAR_VanTho_ROOT", x_pos)
    cfg = {
        "height": 1.55,
        "hunch": 0.68,  # Dấu hỏi nhỏ gập lưng!
        "shoulder_w_scale": 0.90,
        "hip_w_scale": 0.92,
        "thinness": 0.45,
        "left_arm": "hug_box",
        "right_arm": "hug_box",
        "hand_curl": 0.48,
        "footwear": "sandal",
        "footwear_hex": "#3B342E",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Tho_Skin", "#BE9B80")
    baba_mat = make_cloth_mat("Mat_Tho_BaBaNau", "#6B4A32", kind="cotton", worn=True)

    face_cfg = {
        "template": "elder_man",
        "cheek_full": -0.45,
        "eye_sunken": 0.55,
        "eye_bags": 0.90,
        "cloudy_right": True,   # Mắt đục một bên!
        "pitch_deg": -6.0,
        "yaw_deg": 8.0,         # Mắt không nhìn thẳng (day dứt, né tránh)
        "mouth_smile": -0.40,   # Day dứt, căng thẳng — KHÔNG hiền từ thanh thản!
        "brow_hex": "#CFCAC0",
        "brow_thick": 0.95,
        "brow_angle": -0.42,
        "lip_hex": "#9C776B",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("VanTho", skel, face_cfg, skin_mat, col, root)
    build_hair("VanTho", skel, hl, "crew_cut", "#CFCAC0", col, root)
    build_beard("VanTho", skel, hl, "sparse_elder", "#CFCAC0", col, root)
    build_torso_and_limbs("VanTho", skel, cfg, skin_mat, col, root)
    build_ao_baba("VanTho", skel, cfg, baba_mat, col, root, shoulder_towel=True)
    prop_round_glasses("VanTho", skel, hl, col, root, frame_hex="#54504A", tied_thread=True)
    prop_tin_box_and_hammer("VanTho", skel, col, root)
    return root, 1.55


def build_dang_thu_thao(x_pos=-2.55):
    """Đặng Thu Thảo (8 tuổi, 2026 — 1.22m):
    - Tròn nhỏ, gầy vì ốm, màu ấm duy nhất của hiện tại (cam ấm #E9A75A & áo len #F3D9B1)
    - Mặt tròn hơi xanh, tóc ngắn ngang vai (#3A2B22) cài kẹp tóc quả cam
    - Khăn thêu che gáy + CÓ BỚT ĐỎ GIỌT NƯỚC SAU GÁY LỆCH TRÁI!
    - Vòng bạc có chuông (#D7DDE0), cầm bức vẽ ngôi nhà 5 gian
    - TUYỆT ĐỐI KHÔNG máu me, KHÔNG thương tích, KHÔNG cảnh nguy hiểm!
    """
    col, root = _create_char_root("05_DangThuThao", "CHAR_ThuThao_ROOT", x_pos)
    cfg = {
        "height": 1.22,
        "is_child": True,
        "female": True,
        "hunch": 0.08,
        "shoulder_w_scale": 0.92,
        "hip_w_scale": 0.94,
        "thinness": 0.25,
        "stance_w": 0.85,
        "left_arm": "drawing_hold",
        "right_arm": "drawing_hold",
        "hand_curl": 0.32,
        "footwear": "sandal",
        "footwear_hex": "#E2B986",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Thao_PaleChildSkin", "#D4BEA6")  # Hơi xanh/nhợt nhẹ vì ốm, hoàn toàn khỏe sạch
    sweater_mat = make_cloth_mat("Mat_Thao_OrangeSweater", "#E9A75A", kind="knit", value_scale=0.95)
    pajama_mat = make_cloth_mat("Mat_Thao_Pajama", "#F3D9B1", kind="cotton", value_scale=0.95)
    scarf_mat = make_cloth_mat("Mat_Thao_EmbroideredScarf", "#D89A56", kind="cotton", plaid_hex="#7A2A2A", value_scale=0.92)

    face_cfg = {
        "template": "child_round",
        "is_child": True,
        "cheek_full": 0.40,
        "pitch_deg": 4.0,
        "mouth_smile": -0.05,  # Hiền, nhạy, hơi mệt mỏi nhớ bố
        "brow_hex": "#3A2B22",
        "brow_thick": 0.72,
        "brow_angle": -0.18,
        "lip_hex": "#C28B80",
        "has_birthmark": True,  # CÓ bớt đỏ giọt nước sau gáy lệch trái!
    }
    _, hl = build_sculpted_head("ThuThao", skel, face_cfg, skin_mat, col, root)
    build_hair("ThuThao", skel, hl, "child_bob", "#3A2B22", col, root)
    build_torso_and_limbs("ThuThao", skel, cfg, skin_mat, col, root)
    build_child_outfit("ThuThao", skel, cfg, sweater_mat, pajama_mat, scarf_mat, col, root)
    prop_silver_bracelet_and_drawing("ThuThao", skel, col, root)
    return root, 1.22


def build_dang_cong_tuoc(x_pos=-1.55):
    """Đặng Công Tước (52 tuổi, 1906 — 1.68m):
    - Tam giác đáy rộng vững như cột, bề ngang lớn, bụng nở (belly=0.65)
    - Mặt chữ điền, mắt híp, râu ba chòm (#BFB8A8), không cúi đầu (pitch_deg=5)
    - Áo dài gấm chàm (#1F2A4D — KHÔNG hoa văn cung đình!), khăn xếp đen (#111111), hài vải
    - Tay phải chống gậy gỗ mun (#3A2618), tay trái ôm quyển gia phả
    """
    col, root = _create_char_root("06_DangCongTuoc", "CHAR_CongTuoc_ROOT", x_pos)
    cfg = {
        "height": 1.68,
        "hunch": -0.02,
        "shoulder_w_scale": 1.24,  # Bề ngang lớn
        "hip_w_scale": 1.26,       # Tam giác đáy rộng vững như cột!
        "belly": 0.62,             # Bụng nở
        "thinness": -0.35,
        "stance_w": 1.18,
        "left_arm": "book_hip",    # Cầm quyển gia phả
        "right_arm": "cane",       # Chống gậy gỗ mun
        "hand_curl": 0.55,
        "footwear": "cloth_shoe",
        "footwear_hex": "#18171A",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Tuoc_Skin", "#C69B78")
    gam_mat = make_cloth_mat("Mat_Tuoc_GamCham", "#1F2A4D", kind="gam", value_scale=0.88)
    pants_mat = make_cloth_mat("Mat_Tuoc_Pants", "#E5DFD2", kind="silk")

    face_cfg = {
        "template": "patriarch",
        "cheek_full": 0.45,
        "droop_left_eye": 0.35,   # Mắt híp gia trưởng
        "droop_right_eye": 0.35,
        "pitch_deg": 6.0,         # Uy nghiêm, không cúi đầu!
        "mouth_smile": -0.25,
        "brow_hex": "#7D7870",
        "brow_thick": 1.30,
        "brow_angle": 0.35,
        "lip_hex": "#9E6C5E",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("CongTuoc", skel, face_cfg, skin_mat, col, root)
    build_hair("CongTuoc", skel, hl, "khan_xep", "#111111", col, root)
    build_beard("CongTuoc", skel, hl, "rau_ba_chom", "#BFB8A8", col, root)
    build_torso_and_limbs("CongTuoc", skel, cfg, skin_mat, col, root)
    build_trousers("CongTuoc_Pants", skel, cfg, pants_mat, col, root, wide=1.12, under_robe=True)
    build_ao_dai_ngu_than("CongTuoc", skel, cfg, gam_mat, col, root, hem_frac=0.16, flare=1.62, wide_sleeves=1.24)
    prop_ebony_cane_and_genealogy("CongTuoc", skel, col, root)
    return root, 1.68


def build_ong_do_can(x_pos=5.05):
    """Ông Đồ Cẩn (61 tuổi, 1906 — 1.65m):
    - Đường thẳng đứng, gầy lưng thẳng, trán cao, râu bạc dài (#DEDBD2), kính tròn
    - Áo dài thâm bạc màu (#2E2B33), khăn đóng, ống tay xắn
    - Tay phải cử chỉ bắt mạch ba ngón (pulse_hand=True), tay trái xách hòm thuốc có dải xanh lá thuốc (#4F7A52)
    - Dạng hồn: da hơi tái xanh nhẹ, chỉ đỏ tinh tế ở môi (#B3202A, KHÔNG tả thực máu me ghê rợn!)
    """
    col, root = _create_char_root("12_OngDoCan", "CHAR_DoCan_ROOT", x_pos)
    cfg = {
        "height": 1.65,
        "hunch": 0.0,  # Đường thẳng đứng, lưng thẳng!
        "shoulder_w_scale": 0.94,
        "hip_w_scale": 0.92,
        "thinness": 0.38,
        "left_arm": "down",         # Xách hòm thuốc
        "right_arm": "pulse_three", # Tay phải giơ cử chỉ bắt mạch ba ngón!
        "pulse_hand": True,
        "hand_curl": 0.25,
        "footwear": "cloth_shoe",
        "footwear_hex": "#242226",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_DoCan_Skin", "#C2B9AF", ghost=True)
    robe_mat = make_cloth_mat("Mat_DoCan_AoTham", "#2E2B33", kind="cotton", worn=True)
    pants_mat = make_cloth_mat("Mat_DoCan_Pants", "#38353B", kind="cotton", worn=True)

    face_cfg = {
        "template": "elder_man",
        "cheek_full": -0.35,
        "eye_sunken": 0.40,
        "pitch_deg": 0.0,
        "stitched_lips": True,  # Chỉ đỏ tinh tế ở môi (#B3202A)!
        "brow_hex": "#DEDBD2",
        "brow_thick": 1.0,
        "brow_angle": -0.25,
        "ghost": True,
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("DoCan", skel, face_cfg, skin_mat, col, root)
    build_hair("DoCan", skel, hl, "khan_dong", "#232128", col, root)
    build_beard("DoCan", skel, hl, "long_silver", "#DEDBD2", col, root)
    build_torso_and_limbs("DoCan", skel, cfg, skin_mat, col, root)
    build_trousers("DoCan_Pants", skel, cfg, pants_mat, col, root, wide=1.04, under_robe=True)
    build_ao_dai_ngu_than("DoCan", skel, cfg, robe_mat, col, root, hem_frac=0.20, flare=1.28, wide_sleeves=1.08, rolled_sleeves=True)
    prop_do_can_medicine_gear("DoCan", skel, hl, col, root)
    return root, 1.65


def build_thay_bay(x_pos=6.05):
    """Thầy Bày (55 tuổi, 1906 — 1.78m):
    - Cột cao gầy nhất nhóm người thường (1.78m), đầu trọc, má hóp, mắt sâu KHÔNG CHỚP (unblinking=True)
    - Áo tràng đen (#101012) bạc màu (#9A9C9F), thắt DÂY NGŨ SẮC THIẾU MÀU ĐỎ (có sắc lục ma #3F8F63!)
    - Cầm mõ gỗ & chuông đồng rạn, cuộn chỉ đỏ (#B3202A) bên hông, hài cỏ
    - KHÔNG vẽ biếm họa theo sắc tộc!
    """
    col, root = _create_char_root("13_ThayBay", "CHAR_ThayBay_ROOT", x_pos)
    cfg = {
        "height": 1.78,
        "hunch": 0.05,
        "shoulder_w_scale": 0.90,
        "hip_w_scale": 0.86,
        "thinness": 0.60,  # Cột cao gầy!
        "stance_w": 0.86,
        "left_arm": "bell_raise",  # Cầm mõ gỗ
        "right_arm": "bell_raise", # Cầm chuông đồng rạn
        "hand_curl": 0.46,
        "footwear": "sandal",
        "footwear_hex": "#8A7A58",  # Hài cỏ
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_ThayBay_Skin", "#B8A592")
    robe_mat = make_cloth_mat("Mat_ThayBay_AoTrang", "#101012", kind="cotton", worn=True, dirt_hex="#9A9C9F", dirt_amt=0.22)

    face_cfg = {
        "template": "gaunt_monk",
        "cheek_full": -0.82,
        "eye_sunken": 0.90,
        "unblinking": True,     # Mắt sâu mở lạnh không chớp!
        "pitch_deg": -4.0,
        "mouth_smile": -0.25,   # Lạnh, tỉ mỉ, vô cảm
        "brow_hex": "#3B3836",
        "brow_thick": 0.72,
        "brow_angle": 0.22,
        "lip_hex": "#8B746A",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("ThayBay", skel, face_cfg, skin_mat, col, root)
    build_hair("ThayBay", skel, hl, "bald", "#101012", col, root)
    build_beard("ThayBay", skel, hl, "sparse_elder", "#5E5A56", col, root)
    build_torso_and_limbs("ThayBay", skel, cfg, skin_mat, col, root)
    build_ao_trang_thay_bay("ThayBay", skel, cfg, robe_mat, col, root)
    prop_thay_bay_ritual_gear("ThayBay", skel, col, root)
    return root, 1.78


def build_batch_3():
    results = []
    results.append(("VanTho", *build_dang_van_tho(-4.50)))
    results.append(("ThuThao", *build_dang_thu_thao(-2.55)))
    results.append(("CongTuoc", *build_dang_cong_tuoc(-1.55)))
    results.append(("DoCan", *build_ong_do_can(5.05)))
    results.append(("ThayBay", *build_thay_bay(6.05)))
    return results

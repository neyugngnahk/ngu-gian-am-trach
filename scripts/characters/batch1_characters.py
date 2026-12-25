"""Batch 1 (Đợt 1 — Quyết định phong cách, cặp song sinh & Chương 1):
  1. Quỷ Trùng (Hào) — 2.30 m
  2. Đặng Công Hào (người) — 1.71 m
  3. Đặng Công Tín — 1.70 m
  4. Thị Lụa (Mợ Hai) — 1.58 m
  5. Mận — 1.50 m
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
)
from char_garments import (
    build_tattered_huyet_du,
    build_ao_dai_ngu_than,
    build_trousers,
    build_shirt_and_trousers,
    build_ao_tu_than_and_yem,
    build_ao_canh_and_vay,
)
from char_props import (
    prop_quy_trung_roots_and_chains,
    prop_tin_shackle_and_nail,
    prop_thi_lua_details,
    prop_rice_basket_and_hairpin,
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


def build_quy_trung(x_pos=0.75):
    """Quỷ Trùng (Đặng Công Hào — Boss chính, 2.30m):
    - Gù chạm xà, tay dài quá gối, rễ lim tỏa từ ngực
    - Mặt nứt như vỏ gỗ (#4A3526), đất (#2B1D14), mắt đỏ (#C4141B), xích sắt Tín (#55585C)
    - Áo huyết dụ mục rách (#5E1017 — ONLY blood-maroon garment!)
    - Vẫn còn móng út dài & nhẫn ngọc (#5F9E7D) của Hào!
    - KHÔNG sừng, KHÔNG cánh, KHÔNG quỷ phương Tây!
    """
    col, root = _create_char_root("08_QuyTrung_Hao", "CHAR_QuyTrung_ROOT", x_pos)
    cfg = {
        "height": 2.30,
        "is_demon": True,
        "hunch": 0.85,
        "shoulder_w_scale": 1.12,
        "hip_w_scale": 0.88,
        "thinness": 0.45,
        "arm_len_scale": 1.46,  # Hands extend clearly past knees!
        "stance_w": 1.30,
        "left_arm": "horror_chain",
        "right_arm": "horror_long",
        "hand_curl": 0.52,
        "long_pinky_nail": True,
        "jade_ring": True,
        "footwear": "bare",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_QuyTrung_BarkSkin", "#4A3526", bark=True, dark_crevice="#2B1D14")
    robe_mat = make_cloth_mat("Mat_QuyTrung_HuyetDu", "#5E1017", kind="cotton", worn=True, dirt_hex="#2B1D14", dirt_amt=0.45, value_scale=0.64)

    face_cfg = {
        "template": "demon_hao",
        "pitch_deg": -10.0,
        "roll_deg": 8.0,
        "brow_hex": "#2B1D14",
        "brow_thick": 0.65,
        "brow_angle": 0.75,
        "red_glow_eyes": True,
        "mouth_open": 0.78,
        "has_birthmark": False,  # Hào KHÔNG có bớt đỏ!
    }
    _, hl = build_sculpted_head("QuyTrung", skel, face_cfg, skin_mat, col, root)
    build_hair("QuyTrung", skel, hl, "tangled_loose", "#181412", col, root)
    build_torso_and_limbs("QuyTrung", skel, cfg, skin_mat, col, root)
    build_tattered_huyet_du("QuyTrung", skel, cfg, robe_mat, col, root)
    prop_quy_trung_roots_and_chains("QuyTrung", skel, col, root)
    return root, 2.30


def build_dang_cong_hao(x_pos=-0.50):
    """Đặng Công Hào (người, 1906 — 1.71m):
    - Thẳng, đầy đặn, cằm hếch, đẹp mà khó chịu (KHÔNG xấu xí)
    - Cùng khuôn mặt với Tín (template twin_hao_tin), da hồng (#D8A98A), tóc búi vuốt sáp (#141414)
    - Áo the lụa mỡ gà (#E6D7A8), nhẫn ngọc (#5F9E7D), móng út dài, thuận tay phải
    - KHÔNG bớt đỏ!
    """
    col, root = _create_char_root("07_DangCongHao", "CHAR_CongHao_ROOT", x_pos)
    cfg = {
        "height": 1.71,
        "hunch": -0.04,  # Erect, chest slightly puffed out
        "shoulder_w_scale": 1.06,
        "hip_w_scale": 1.04,
        "belly": 0.14,
        "thinness": -0.15,  # Well-fed fuller build compared to gaunt Tín
        "left_arm": "behind_back",
        "right_arm": "arrogant_tap",  # Right-handed, raised slightly showing jade ring & long pinky nail!
        "hand_curl": 0.25,
        "long_pinky_nail": True,
        "jade_ring": True,
        "footwear": "cloth_shoe",
        "footwear_hex": "#1B1918",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Hao_Skin", "#D8A98A")
    silk_mat = make_cloth_mat("Mat_Hao_LuaMoGa", "#E6D7A8", kind="silk")
    pants_mat = make_cloth_mat("Mat_Hao_Pants", "#EDE8DC", kind="silk")

    face_cfg = {
        "template": "twin_hao_tin",
        "cheek_full": 0.35,  # Fuller healthier face than Tín
        "pitch_deg": 9.0,    # Cằm hếch (raised arrogant chin!)
        "yaw_deg": -5.0,
        "mouth_smile": 0.35, # Cười mỉa (subtle sneering smirk)
        "brow_hex": "#141414",
        "brow_thick": 1.05,
        "brow_angle": 0.25,
        "lip_hex": "#B87A6A",
        "has_birthmark": False,  # Hào KHÔNG có bớt đỏ!
    }
    _, hl = build_sculpted_head("CongHao", skel, face_cfg, skin_mat, col, root)
    build_hair("CongHao", skel, hl, "slick_bun", "#141414", col, root, glossy=True)
    build_torso_and_limbs("CongHao", skel, cfg, skin_mat, col, root)
    build_trousers("CongHao_Pants", skel, cfg, pants_mat, col, root, wide=1.08, under_robe=True)
    build_ao_dai_ngu_than("CongHao", skel, cfg, silk_mat, col, root, hem_frac=0.22, flare=1.35, wide_sleeves=1.12)
    return root, 1.71


def build_dang_cong_tin(x_pos=2.00):
    """Đặng Công Tín (1906 — 1.70m):
    - Đường mảnh, rất gầy, vai lệch, chân co nhẹ
    - CÙNG KHUÔN MẶT VỚI HÀO (template twin_hao_tin), nhưng da xanh (#B9B7A8), môi nhợt, tóc xõa (#141414)
    - CÓ bớt giọt nước đỏ sau gáy lệch trái!
    - Áo vải trắng cũ rộng thùng thình (#D9D8D2) rủ lệch vai
    - Thuận tay trái (cầm đinh khắc chữ), xích sắt cổ chân (#55585C)
    """
    col, root = _create_char_root("09_DangCongTin", "CHAR_CongTin_ROOT", x_pos)
    cfg = {
        "height": 1.70,
        "hunch": 0.32,
        "shoulder_w_scale": 0.90,
        "hip_w_scale": 0.86,
        "thinness": 0.62,       # Rất gầy!
        "shoulder_asym": -0.55, # Vai lệch!
        "limp_left": 0.30,      # Chân co nhẹ theo tầm xích!
        "left_arm": "recorder", # Left-handed holding carving nail slightly raised
        "right_arm": "cough_sleeve",  # Holding sleeve near chest/coughing posture
        "hand_curl": 0.45,
        "footwear": "bare",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Tin_PaleSkin", "#B9B7A8", ghost=True)
    tunic_mat = make_cloth_mat("Mat_Tin_OldWhite", "#D9D8D2", kind="cotton", worn=True, dirt_hex="#6D6A62", dirt_amt=0.25)
    pants_mat = make_cloth_mat("Mat_Tin_OldPants", "#B6B3A8", kind="cotton", worn=True)

    face_cfg = {
        "template": "twin_hao_tin",  # EXACT SAME facial bone structure as Hào!
        "cheek_full": -0.68,         # Gaunt/hollowed from confinement
        "eye_sunken": 0.55,
        "eye_bags": 0.75,
        "pitch_deg": -8.0,           # Downcast weary gaze
        "roll_deg": -5.0,
        "mouth_smile": -0.35,
        "brow_hex": "#141414",
        "brow_thick": 1.0,
        "brow_angle": -0.38,         # Worried/enduring brows
        "lip_hex": "#8F8B82",        # Môi nhợt
        "ghost": True,
        "has_birthmark": True,       # CÓ bớt đỏ giọt nước sau gáy lệch trái!
    }
    _, hl = build_sculpted_head("CongTin", skel, face_cfg, skin_mat, col, root)
    build_hair("CongTin", skel, hl, "tangled_loose", "#141414", col, root)
    build_torso_and_limbs("CongTin", skel, cfg, skin_mat, col, root)
    build_shirt_and_trousers(
        "CongTin", skel, cfg, tunic_mat, pants_mat, col, root,
        collar_closed=False, pant_len=0.90, pant_wide=1.18,
        sleeve_len=0.94, sleeve_wide=1.28, oversized_tuck=True, drop_left_sh=True
    )
    prop_tin_shackle_and_nail("CongTin", skel, col, root)
    return root, 1.70


def build_thi_lua(x_pos=3.05):
    """Thị Lụa / Mợ Hai (1906 — 1.58m):
    - Hình khối giọt dài: tóc đen dài xõa chạm đất & quần lĩnh đen (#0D0D0F) đổ xuống đất
    - Áo tứ thân nâu non (#9A7355), yếm sen (#E9B4A8), da hồn ma trắng bệch (#E8EBE6)
    - Đầu ngón tay nhuộm đỏ (#8E1C24), móng tay lành không gãy, vết dây ở cổ, chân trần
    - KHÔNG váy trắng kiểu ma phương Đông rập khuôn!
    """
    col, root = _create_char_root("10_ThiLua_MoHai", "CHAR_ThiLua_ROOT", x_pos)
    cfg = {
        "height": 1.58,
        "female": True,
        "hunch": 0.06,
        "shoulder_w_scale": 0.88,
        "hip_w_scale": 0.94,
        "thinness": 0.30,
        "stance_w": 0.85,
        "left_arm": "ghost_float",
        "right_arm": "ghost_float",
        "hand_curl": 0.16,
        "red_fingertips": True,  # Đầu ngón nhuộm đỏ (#8E1C24), móng lành!
        "footwear": "bare",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Lua_GhostSkin", "#E8EBE6", ghost=True, wet=True)
    tuthan_mat = make_cloth_mat("Mat_Lua_TuThan", "#9A7355", kind="cotton", worn=True)
    yem_mat = make_cloth_mat("Mat_Lua_YemSen", "#E9B4A8", kind="silk")
    linh_mat = make_cloth_mat("Mat_Lua_LinhDen", "#0D0D0F", kind="linh")

    face_cfg = {
        "template": "woman_oval",
        "cheek_full": -0.25,
        "eye_sunken": 0.45,
        "pitch_deg": -5.0,
        "mouth_smile": -0.15,
        "brow_hex": "#121214",
        "brow_thick": 0.72,
        "brow_angle": -0.28,
        "lip_hex": "#A89B9A",
        "ghost": True,
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("ThiLua", skel, face_cfg, skin_mat, col, root)
    build_hair("ThiLua", skel, hl, "ghost_floor", "#0B0B0D", col, root, wet=True)
    build_torso_and_limbs("ThiLua", skel, cfg, skin_mat, col, root)
    build_ao_tu_than_and_yem("ThiLua", skel, cfg, tuthan_mat, yem_mat, linh_mat, col, root)
    prop_thi_lua_details("ThiLua", skel, col, root)
    return root, 1.58


def build_man(x_pos=4.05):
    """Mận (16 tuổi, 1906 — 1.50m):
    - Nhỏ, gọn, nhanh nhẹn, mặt tròn hiền, tóc vấn cài trâm gỗ hoa mận (#C89B6A)
    - Áo cánh nâu (#8A5A3B) có vai áo vá, váy đen (#1A1A1A), chân đất, ôm rá vo gạo (#E6DCC4)
    - TUYỆT ĐỐI KHÔNG máu me, KHÔNG thương tích, KHÔNG thi thể!
    """
    col, root = _create_char_root("11_Man", "CHAR_Man_ROOT", x_pos)
    cfg = {
        "height": 1.50,
        "female": True,
        "hunch": 0.10,
        "shoulder_w_scale": 0.86,
        "hip_w_scale": 0.90,
        "thinness": 0.12,
        "stance_w": 0.88,
        "left_arm": "basket",
        "right_arm": "basket",
        "hand_curl": 0.42,
        "footwear": "bare",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Man_Skin", "#CFA88C")
    blouse_mat = make_cloth_mat("Mat_Man_AoCanh", "#8A5A3B", kind="cotton", worn=True)
    skirt_mat = make_cloth_mat("Mat_Man_VayDen", "#1A1A1A", kind="cotton", worn=True)

    face_cfg = {
        "template": "girl_round",
        "cheek_full": 0.40,
        "pitch_deg": 2.0,
        "yaw_deg": 6.0,
        "mouth_smile": -0.10,  # Slightly startled/shy watchful expression
        "brow_hex": "#1E1815",
        "brow_thick": 0.78,
        "brow_angle": -0.22,
        "lip_hex": "#BA7B70",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("Man", skel, face_cfg, skin_mat, col, root)
    build_hair("Man", skel, hl, "peasant_bun", "#181412", col, root)
    build_torso_and_limbs("Man", skel, cfg, skin_mat, col, root)
    build_ao_canh_and_vay("Man", skel, cfg, blouse_mat, skirt_mat, col, root, shoulder_patch=True)
    prop_rice_basket_and_hairpin("Man", skel, hl, col, root)
    return root, 1.50


def build_batch_1():
    results = []
    results.append(("CongHao", *build_dang_cong_hao(-0.50)))
    results.append(("QuyTrung", *build_quy_trung(0.75)))
    results.append(("CongTin", *build_dang_cong_tin(2.00)))
    results.append(("ThiLua", *build_thi_lua(3.05)))
    results.append(("Man", *build_man(4.05)))
    return results

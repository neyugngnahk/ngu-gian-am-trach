"""Batch 2 (Đợt 2 — Cần cho bản chơi thử):
  6. Đặng Nhật Minh — 1.72 m (X = -6.50)
  7. Đặng Văn Khải — 1.70 m (X = -5.50)
  8. Đặng Quốc Hưng — 1.73 m (X = -3.50)
  9. Lão Quản Gia — 1.62 m (X = +7.05)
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
    build_jacket_over_tee,
    build_shirt_and_trousers,
    build_ao_dai_ngu_than,
    build_trousers,
)
from char_props import (
    prop_storm_lantern,
    prop_brocade_bag,
    prop_brass_keyring,
    prop_cassette_recorder,
    prop_paper_lantern,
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


def build_dang_nhat_minh(x_pos=-6.50):
    """Đặng Nhật Minh (29 tuổi, 2026 — 1.72m):
    - Chữ nhật đứng, gầy, vai hơi khum (ngồi máy tính nhiều), KHÔNG dáng anh hùng cơ bắp
    - Mặt xương, quầng mắt, tóc đen ngắn dính mưa, lông mày rậm giống hệt cha (template father_son_hung_minh)
    - CÓ bớt giọt nước đỏ sau gáy lệch trái!
    - Áo khoác gió xanh rêu (#4A5A45), áo thun xám (#8C8C88), kaki sẫm (#4B4436), giày thể thao lấm bùn
    - Đèn bão cầm TAY TRÁI (+X), túi vải thổ cẩm (#7A2A2A) lệch hông phải
    """
    col, root = _create_char_root("01_DangNhatMinh", "CHAR_NhatMinh_ROOT", x_pos)
    cfg = {
        "height": 1.72,
        "hunch": 0.20,  # Vai hơi khum
        "shoulder_w_scale": 0.96,
        "hip_w_scale": 0.94,
        "thinness": 0.32,
        "left_arm": "lantern",  # Đèn bão tay trái (+X)!
        "right_arm": "down",
        "hand_curl": 0.48,
        "footwear": "sneakers",
        "footwear_hex": "#3C3A36",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Minh_Skin", "#C8A27E", wet=True)
    jacket_mat = make_cloth_mat("Mat_Minh_Jacket", "#4A5A45", kind="windbreaker", worn=True)
    tee_mat = make_cloth_mat("Mat_Minh_Tee", "#8C8C88", kind="cotton")
    pants_mat = make_cloth_mat("Mat_Minh_Khaki", "#4B4436", kind="cotton", worn=True, dirt_hex="#3E3224", dirt_amt=0.35)

    face_cfg = {
        "template": "father_son_hung_minh",  # Same bony face & thick eyebrows as Hưng!
        "cheek_full": -0.35,
        "eye_bags": 0.85,
        "eye_sunken": 0.35,
        "pitch_deg": -3.0,
        "mouth_smile": -0.22,  # Guarded, skeptical, calm tension
        "brow_hex": "#161412",
        "brow_thick": 1.55,
        "brow_angle": 0.20,
        "lip_hex": "#A87464",
        "has_birthmark": True,  # CÓ bớt đỏ sau gáy lệch trái!
    }
    _, hl = build_sculpted_head("NhatMinh", skel, face_cfg, skin_mat, col, root)
    build_hair("NhatMinh", skel, hl, "short_rain", "#161412", col, root, wet=True)
    build_torso_and_limbs("NhatMinh", skel, cfg, skin_mat, col, root)
    build_jacket_over_tee("NhatMinh", skel, cfg, jacket_mat, tee_mat, pants_mat, col, root)
    prop_storm_lantern("NhatMinh", skel["l_wrist"], col, root)
    prop_brocade_bag("NhatMinh", skel, col, root)
    return root, 1.72


def build_dang_van_khai(x_pos=-5.50):
    """Đặng Văn Khải (54 tuổi, 2026 — 1.70m):
    - Khối vuông đặc, đậm người, đứng QUÁ THẲNG nhưng lưng trên hơi còng, cổ cài kín
    - Mặt vuông, tóc muối tiêu (#8D8D92) rẽ ngôi gọn, mắt đỏ vì mất ngủ (bloodshot!), KHÔNG cười gian ác lộ liễu
    - Sơ mi ngà cài kín cổ (#E8E2D0) bên trong áo the đen (#141414) CÓ SÁP ĐỎ dính mép áo!
    - Quần tây tối, dép da, tay xoay chùm chìa khóa đồng (#A07A2C)
    - KHÔNG bớt đỏ!
    """
    col, root = _create_char_root("02_DangVanKhai", "CHAR_VanKhai_ROOT", x_pos)
    cfg = {
        "height": 1.70,
        "hunch": 0.14,  # Slight hunched upper back yet rigid upright stance
        "shoulder_w_scale": 1.12,
        "hip_w_scale": 1.08,
        "belly": 0.12,
        "thinness": -0.22,  # Đậm người, từng khỏe
        "stance_w": 0.92,
        "left_arm": "rigid_down",
        "right_arm": "keys_front",  # Holding/turning brass keyring in front!
        "hand_curl": 0.50,
        "footwear": "sandal",
        "footwear_hex": "#2A201A",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Khai_Skin", "#C49E7D")
    shirt_mat = make_cloth_mat("Mat_Khai_IvoryShirt", "#E8E2D0", kind="cotton", value_scale=0.92)
    aothe_mat = make_cloth_mat("Mat_Khai_AoTheDen", "#141414", kind="silk", value_scale=0.80)
    pants_mat = make_cloth_mat("Mat_Khai_Trousers", "#1B1B1E", kind="cotton")

    face_cfg = {
        "template": "patriarch",
        "jaw_w": 1.14,
        "cheek_full": 0.05,
        "eye_bags": 0.95,
        "bloodshot": True,      # Mắt đỏ vì mất ngủ!
        "pitch_deg": 2.0,
        "mouth_smile": -0.32,   # Controlled, stern, suppressed — NO evil grin!
        "brow_hex": "#5E5E62",
        "brow_thick": 1.25,
        "brow_angle": 0.32,
        "lip_hex": "#9E6D62",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("VanKhai", skel, face_cfg, skin_mat, col, root)
    build_hair("VanKhai", skel, hl, "neat_part", "#8D8D92", col, root, salt_pepper=True)
    build_torso_and_limbs("VanKhai", skel, cfg, skin_mat, col, root)
    build_trousers("VanKhai_Pants", skel, cfg, pants_mat, col, root, wide=1.06, under_robe=True)
    # Buttoned ivory shirt collar peeking clearly at throat under black áo the!
    from char_garments import build_standing_collar
    build_standing_collar("VanKhai_InnerIvory", skel, shirt_mat, col, root, height_frac=0.032, radius_scale=0.95)
    build_ao_dai_ngu_than(
        "VanKhai", skel, cfg, aothe_mat, col, root,
        hem_frac=0.25, flare=1.22, collar=True, wide_sleeves=1.10, wax_drips=True
    )
    prop_brass_keyring("VanKhai", skel["r_wrist"], col, root)
    return root, 1.70


def build_dang_quoc_hung(x_pos=-3.50):
    """Đặng Quốc Hưng (28 tuổi, 1996 — 1.73m):
    - Cùng khung xương và gương mặt với Minh (template father_son_hung_minh)
    - Nghiêng nhẹ vì chấn thương chân trái (limp_left), gầy rắn
    - Ria mỏng, tóc rẽ ngôi kiểu 90, sơ mi kẻ xanh (#9DB7CC), quần kaki (#8A7D5A), thắt lưng to (#2F2A26), dép rọ
    - Cầm máy ghi âm cassette (Walkman), CÓ bớt giọt nước đỏ sau gáy lệch trái!
    """
    col, root = _create_char_root("04_DangQuocHung", "CHAR_QuocHung_ROOT", x_pos)
    cfg = {
        "height": 1.73,
        "hunch": 0.08,
        "shoulder_w_scale": 1.00,
        "hip_w_scale": 0.94,
        "thinness": 0.25,  # Gầy rắn
        "limp_left": 0.55, # Nghiêng rõ vì chân trái gãy/lết!
        "left_arm": "down",
        "right_arm": "recorder",  # Cầm máy ghi âm cassette!
        "hand_curl": 0.45,
        "footwear": "sandal",
        "footwear_hex": "#3B322A",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_Hung_Skin", "#C8A27E")
    shirt_mat = make_cloth_mat("Mat_Hung_PlaidShirt", "#9DB7CC", kind="cotton", plaid_hex="#465D74", value_scale=0.92)
    pants_mat = make_cloth_mat("Mat_Hung_Kaki", "#8A7D5A", kind="cotton", worn=True)

    face_cfg = {
        "template": "father_son_hung_minh",  # Identical bone structure & thick brows to Minh!
        "cheek_full": -0.20,
        "pitch_deg": 2.0,
        "roll_deg": -3.0,
        "mouth_smile": 0.28,  # Ấm áp, hay cười khẽ tự trấn an
        "brow_hex": "#181512",
        "brow_thick": 1.55,
        "brow_angle": -0.08,
        "lip_hex": "#AD7868",
        "has_birthmark": True,  # CÓ bớt đỏ sau gáy lệch trái!
    }
    _, hl = build_sculpted_head("QuocHung", skel, face_cfg, skin_mat, col, root)
    build_hair("QuocHung", skel, hl, "part_90s", "#181512", col, root)
    build_beard("QuocHung", skel, hl, "thin_mustache", "#1A1614", col, root)
    build_torso_and_limbs("QuocHung", skel, cfg, skin_mat, col, root)
    build_shirt_and_trousers(
        "QuocHung", skel, cfg, shirt_mat, pants_mat, col, root,
        belt_hex="#2F2A26", collar_closed=True, pant_wide=1.08, sleeve_wide=1.08
    )
    prop_cassette_recorder("QuocHung", skel["r_wrist"], col, root)
    return root, 1.73


def build_lao_quan_gia(x_pos=7.05):
    """Lão Quản Gia (58 tuổi, 1906 — 1.62m):
    - Thấp đậm, chân vòng kiềng (bow_legs), khối đèn lồng chìa ra ngang mặt (KHÔNG to khỏe như đô tể!)
    - Mặt bì, MỘT MẮT SỤP (droop_left_eye=0.88), búi tó nhỏ, nghiêng tai phải để nghe
    - Áo nâu ngắn (#6E4B30), quần ống què (#2A2420), thắt lưng vải, guốc mộc (#A9773F)
    - Giơ đèn lồng giấy (#D99A35) ngang mặt!
    """
    col, root = _create_char_root("14_LaoQuanGia", "CHAR_QuanGia_ROOT", x_pos)
    cfg = {
        "height": 1.62,
        "hunch": 0.34,
        "shoulder_w_scale": 1.06,
        "hip_w_scale": 1.08,
        "belly": 0.28,
        "thinness": -0.25,     # Thấp đậm
        "bow_legs": 0.85,      # Chân vòng kiềng đặc trưng!
        "stance_w": 1.18,
        "left_arm": "lantern_high",  # Giơ đèn lồng giấy ngang mặt!
        "right_arm": "down",
        "hand_curl": 0.52,
        "footwear": "clogs",         # Guốc mộc (#A9773F)!
        "footwear_hex": "#A9773F",
    }
    skel = compute_skeleton(cfg)
    skin_mat = make_skin_mat("Mat_QuanGia_Skin", "#B89072")
    jacket_mat = make_cloth_mat("Mat_QuanGia_AoNau", "#6E4B30", kind="cotton", worn=True)
    pants_mat = make_cloth_mat("Mat_QuanGia_Quan", "#2A2420", kind="cotton", worn=True)

    face_cfg = {
        "template": "stocky_warden",
        "cheek_full": 0.25,
        "droop_left_eye": 0.88,  # Một mắt sụp!
        "pitch_deg": 4.0,
        "roll_deg": 7.0,         # Nghiêng tai phải (-X) lắng nghe!
        "yaw_deg": 8.0,
        "mouth_smile": 0.18,     # Cười gằn lạnh lẽo
        "brow_hex": "#3B3734",
        "brow_thick": 1.15,
        "brow_angle": 0.42,
        "lip_hex": "#926A5E",
        "has_birthmark": False,
    }
    _, hl = build_sculpted_head("QuanGia", skel, face_cfg, skin_mat, col, root)
    build_hair("QuanGia", skel, hl, "small_bun", "#383432", col, root)
    build_torso_and_limbs("QuanGia", skel, cfg, skin_mat, col, root)
    build_shirt_and_trousers(
        "QuanGia", skel, cfg, jacket_mat, pants_mat, col, root,
        short_jacket=True, belt_hex="#3B2E24", collar_closed=False,
        pant_len=0.80, pant_wide=1.18, sleeve_len=0.86, sleeve_wide=1.12
    )
    prop_paper_lantern("QuanGia", skel["l_wrist"], col, root)
    return root, 1.62


def build_batch_2():
    results = []
    results.append(("NhatMinh", *build_dang_nhat_minh(-6.50)))
    results.append(("VanKhai", *build_dang_van_khai(-5.50)))
    results.append(("QuocHung", *build_dang_quoc_hung(-3.50)))
    results.append(("QuanGia", *build_lao_quan_gia(7.05)))
    return results

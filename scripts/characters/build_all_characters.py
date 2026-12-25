"""Master builder, checklist auditor, renderer, and GLB exporter for all 14 Ngũ Gian Âm Trạch 3D characters."""
import os
import sys
import importlib
import bpy
from mathutils import Vector

SCRIPTS_DIR = r"C:\Users\admin\Gameeeeeeee\scripts\characters"
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import char_core
import char_anatomy
import char_garments
import char_props
import char_studio
import batch1_characters
import batch2_characters
import batch3_characters


CHARACTER_COLS = [
    ("01_DangNhatMinh",      "CHAR_NhatMinh_ROOT", "01_DangNhatMinh.glb",       1.72),
    ("02_DangVanKhai",       "CHAR_VanKhai_ROOT",  "02_DangVanKhai.glb",        1.70),
    ("03_DangVanTho_OngNoi", "CHAR_VanTho_ROOT",   "03_DangVanTho_OngNoi.glb",  1.55),
    ("04_DangQuocHung",      "CHAR_QuocHung_ROOT", "04_DangQuocHung.glb",       1.73),
    ("05_DangThuThao",       "CHAR_ThuThao_ROOT",  "05_DangThuThao.glb",        1.22),
    ("06_DangCongTuoc",      "CHAR_CongTuoc_ROOT", "06_DangCongTuoc.glb",       1.68),
    ("07_DangCongHao",       "CHAR_CongHao_ROOT",  "07_DangCongHao_Nguoi.glb",  1.71),
    ("08_QuyTrung_Hao",      "CHAR_QuyTrung_ROOT", "08_QuyTrung_Hao.glb",       2.30),
    ("09_DangCongTin",       "CHAR_CongTin_ROOT",  "09_DangCongTin.glb",        1.70),
    ("10_ThiLua_MoHai",      "CHAR_ThiLua_ROOT",   "10_ThiLua_MoHai.glb",       1.58),
    ("11_Man",               "CHAR_Man_ROOT",      "11_Man.glb",                1.50),
    ("12_OngDoCan",          "CHAR_DoCan_ROOT",    "12_OngDoCan.glb",           1.65),
    ("13_ThayBay",           "CHAR_ThayBay_ROOT",  "13_ThayBay.glb",            1.78),
    ("14_LaoQuanGia",        "CHAR_QuanGia_ROOT",  "14_LaoQuanGia.glb",         1.62),
]


def reload_all():
    for m in (char_core, char_anatomy, char_garments, char_props, char_studio,
              batch1_characters, batch2_characters, batch3_characters):
        importlib.reload(m)


def build_all():
    reload_all()
    char_studio.setup_studio(lineup_span=16.0)
    b1 = batch1_characters.build_batch_1()
    b2 = batch2_characters.build_batch_2()
    b3 = batch3_characters.build_batch_3()
    all_map = {n: (r, h) for n, r, h in (b1 + b2 + b3)}
    bpy.context.view_layer.update()
    return all_map


def audit_design_rules():
    """Programmatically verify Page 5 approval rules from ho-so-concept-nhan-vat.docx."""
    birthmark_owners = []
    huyet_du_owners = []
    heights = {}

    for col_name, root_name, _, target_h in CHARACTER_COLS:
        col = bpy.data.collections.get(col_name)
        if col is None:
            continue
        min_z, max_z = 1e9, -1e9
        for obj in col.objects:
            if "BotDo_Birthmark" in obj.name:
                birthmark_owners.append(col_name)
            if obj.type == "MESH":
                for m in obj.data.materials:
                    if m and "HuyetDu" in m.name and col_name not in huyet_du_owners:
                        huyet_du_owners.append(col_name)
                # Measure head/body max height (excluding protruding roots/turban spikes if any)
                if any(k in obj.name for k in ("Head", "HairCap", "Foot", "Leg")):
                    for v in obj.data.vertices:
                        wz = (obj.matrix_world @ v.co).z
                        min_z = min(min_z, wz)
                        max_z = max(max_z, wz)
        heights[col_name] = {"target_m": target_h, "measured_head_top_m": round(max_z, 3), "foot_min_m": round(min_z, 3)}

    return {
        "birthmark_owners": sorted(birthmark_owners),
        "expected_birthmark_owners": ["01_DangNhatMinh", "04_DangQuocHung", "05_DangThuThao", "09_DangCongTin"],
        "birthmark_rule_pass": sorted(birthmark_owners) == ["01_DangNhatMinh", "04_DangQuocHung", "05_DangThuThao", "09_DangCongTin"],
        "huyet_du_owners": huyet_du_owners,
        "huyet_du_rule_pass": huyet_du_owners == ["08_QuyTrung_Hao"],
        "heights": heights,
    }


def export_all_glbs():
    exported = []
    for col_name, _, fname, _ in CHARACTER_COLS:
        p = char_studio.export_character_glb(col_name, fname)
        if p and os.path.exists(p):
            exported.append((fname, os.path.getsize(p)))

    # Also export complete 14-character lineup GLB (excluding studio wall/lights)
    bpy.ops.object.select_all(action="DESELECT")
    for col_name, _, _, _ in CHARACTER_COLS:
        col = bpy.data.collections.get(col_name)
        if col:
            for o in col.objects:
                o.select_set(True)
    lineup_glb = os.path.join(char_studio.EXPORTS_DIR, "00_NguGianAmTrach_All14Characters_Lineup.glb")
    bpy.ops.export_scene.gltf(filepath=lineup_glb, export_format="GLB", use_selection=True, export_apply=True)
    if os.path.exists(lineup_glb):
        exported.append(("00_NguGianAmTrach_All14Characters_Lineup.glb", os.path.getsize(lineup_glb)))
    return exported

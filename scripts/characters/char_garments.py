"""Authentic Vietnamese period (1906) and modern (1996/2026) draped 3D garment builders (seamless shoulders, zero hip clipping)."""
import math
import bpy
import bmesh
from mathutils import Vector
from char_core import (
    create_mesh_from_rings,
    create_tube,
    create_sphere_mesh,
    create_box_mesh,
    resample_polyline,
    add_solidify,
    add_subsurf,
    shade_smooth_obj,
    make_cloth_mat,
    make_wax_mat,
    make_metal_mat,
)


def _draped_torso_rings(skel, cfg, z_levels, widths_scale, flare_bot=1.0,
                        fold_amp=0.015, fold_freq=9, open_front=0.0,
                        drop_left_sh=False, tattered=False):
    H = skel["H"]
    belly = cfg.get("belly", 0.0)
    thin = cfg.get("thinness", 0.0)
    hunch = cfg.get("hunch", 0.0)
    w_s = 1.0 - 0.22 * thin
    sh_hw = skel["sh_hw"]
    hip_hw = skel["hip_hw"]

    landmarks = [
        (0.0, Vector((skel["pelvis"].x, 0.0, 0.0))),
        (skel["crotch_z"] * 0.6, Vector((skel["pelvis"].x, skel["pelvis"].y * 0.5, skel["crotch_z"] * 0.6))),
        (skel["pelvis"].z, skel["pelvis"]),
        (skel["waist"].z, skel["waist"]),
        (skel["chest"].z, skel["chest"]),
        (skel["neck_base"].z, skel["neck_base"]),
    ]

    def spine_at(z):
        if z <= landmarks[0][0]:
            return Vector((landmarks[0][1].x, landmarks[0][1].y, z))
        for i in range(len(landmarks) - 1):
            z0, p0 = landmarks[i]
            z1, p1 = landmarks[i + 1]
            if z0 <= z <= z1:
                u = (z - z0) / max(1e-6, z1 - z0)
                p = p0.lerp(p1, u)
                p.z = z
                return p
        p = landmarks[-1][1].copy()
        p.z = z
        return p

    n_seg = 26
    rings = []
    z_min, z_max = min(z_levels), max(z_levels)
    for idx, (z, sc) in enumerate(zip(z_levels, widths_scale)):
        t_down = 1.0 - (z - z_min) / max(1e-6, z_max - z_min)
        c = spine_at(z)

        if z >= skel["chest"].z:
            # Smoothly taper top neck opening from shoulder width toward collar!
            u_top = min(1.0, max(0.0, (z - skel["chest"].z) / max(1e-6, skel["neck_base"].z - skel["chest"].z)))
            rx = (sh_hw * 1.08 * (1.0 - 0.42 * u_top)) * w_s * sc
            fy = (0.078 * H * (1.0 - 0.30 * u_top) * w_s + belly * 0.025 * H * (1.0 - u_top)) * sc
            by = (0.078 * H * (1.0 - 0.25 * u_top) * w_s + hunch * 0.032 * H) * sc
        elif z >= skel["waist"].z:
            u = (z - skel["waist"].z) / max(1e-6, skel["chest"].z - skel["waist"].z)
            rx = (hip_hw * (1.0 - u) + sh_hw * u) * 1.12 * w_s * sc
            fy = ((0.068 + 0.010 * u) * H * w_s + belly * (0.075 - 0.04 * u) * H) * sc
            by = (0.070 * H * w_s + hunch * 0.02 * H) * sc
        else:
            u = max(0.0, (skel["waist"].z - z) / max(1e-6, skel["waist"].z))
            rx = hip_hw * (1.28 + (flare_bot - 1.0) * u * 1.38) * w_s * sc
            fy = (0.078 * H * w_s + belly * 0.055 * H * max(0.0, 1.0 - u * 1.5)) * (1.0 + (flare_bot - 1.0) * u * 1.1) * sc
            by = (0.084 * H * w_s) * (1.0 + (flare_bot - 1.0) * u * 1.15) * sc

        ring = []
        for j in range(n_seg):
            if open_front > 0.0:
                ang_f = open_front + (2.0 * math.pi - 2.0 * open_front) * (j / (n_seg - 1))
                ca, sa = math.sin(ang_f), -math.cos(ang_f)
            else:
                ang = 2.0 * math.pi * j / n_seg
                ca, sa = math.cos(ang), math.sin(ang)

            ry = fy if sa < 0 else by
            fold = 1.0 + fold_amp * (0.20 + 0.95 * t_down) * math.sin(j * fold_freq * (2.0 * math.pi / n_seg) + idx * 0.25)
            z_jag = -0.045 * H * abs(math.sin(j * 1.7 + 0.4)) * ((t_down - 0.55) / 0.45) if (tattered and t_down > 0.55) else 0.0
            sh_drop = -0.025 * H if (drop_left_sh and idx <= 1 and ca > 0.35) else 0.0
            ring.append(Vector((c.x + ca * rx * fold, c.y + sa * ry * fold, z + z_jag + sh_drop)))
        rings.append(ring)
    return rings


def _build_open_cloth_mesh(name, rings, col, parent, mat, thickness=0.004, subsurf=1):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    n_r = len(rings)
    n_s = len(rings[0])
    bm_rings = [[bm.verts.new(v) for v in r] for r in rings]
    for i in range(n_r - 1):
        for j in range(n_s - 1):
            bm.faces.new((bm_rings[i][j], bm_rings[i][j + 1], bm_rings[i + 1][j + 1], bm_rings[i + 1][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.parent = parent
    obj.data.materials.append(mat)
    shade_smooth_obj(obj)
    add_solidify(obj, thickness=thickness, offset=1.0)
    if subsurf > 0:
        add_subsurf(obj, levels=subsurf, render_levels=2)
    return obj


def build_sleeves(name, skel, cfg, mat, col, parent, length_frac=0.92,
                  wide=1.0, cuff_flare=1.0, rolled=False, loose_drop=1.0):
    """Seamless tapered clothing sleeves blending cleanly into torso shoulder line (NO boxy shoulder pads!)."""
    H = skel["H"]
    thin = cfg.get("thinness", 0.0)
    w_s = (1.0 - 0.22 * thin) * loose_drop
    r_sh = H * 0.035 * w_s * wide
    r_el = H * 0.030 * w_s * wide
    r_cu = H * 0.025 * w_s * wide * cuff_flare

    for side, tag, sh, el, wr in (
        (+1, "L", skel["l_sh"], skel["l_elbow"], skel["l_wrist"]),
        (-1, "R", skel["r_sh"], skel["r_elbow"], skel["r_wrist"]),
    ):
        # Start gently INSIDE the upper torso deltoid and taper smoothly out!
        sh_in = sh + Vector((-side * 0.032 * H, 0.0, -0.008 * H))
        sh_mid = sh + Vector((side * 0.004 * H, 0.0, -0.010 * H))
        if length_frac < 0.5:
            end_pt = sh_mid.lerp(el, length_frac * 2.0)
            pts = resample_polyline([sh_in, sh_mid, sh_mid.lerp(end_pt, 0.5), end_pt], 7)
            rads = [r_sh * 0.65, r_sh * 0.98, r_sh * 0.95, r_sh * 0.92, r_el * 1.02, r_el, r_el]
        else:
            u = (length_frac - 0.5) * 2.0
            end_pt = el.lerp(wr, min(1.0, u))
            pts = resample_polyline([sh_in, sh_mid, (sh_mid + el) * 0.5, el, el.lerp(end_pt, 0.5), end_pt], 10)
            rads = [
                r_sh * 0.62, r_sh * 0.96, r_sh * 0.98, r_sh * 0.94, r_el * 1.02,
                r_el * 0.98, r_el * 0.95, r_cu * 1.02, r_cu, r_cu * (1.12 if rolled else 1.02),
            ]
        create_tube(
            f"{name}_Sleeve_{tag}", pts, rads, col, parent=parent, mat=mat,
            segs=12, cap_start=True, cap_end=False, subsurf=1, fold_amp=0.04, fold_freq=5
        )
        if rolled:
            c_dir = (end_pt - el).normalized()
            create_tube(f"{name}_CuffRoll_{tag}", [end_pt - c_dir * 0.025 * H, end_pt], [r_cu * 1.24, r_cu * 1.26], col, parent=parent, mat=mat, segs=12, subsurf=1)


def build_trousers(name, skel, cfg, mat, col, parent, wide=1.0, length_frac=0.98,
                   flare_floor=False, belt_hex=None, under_robe=False):
    """Cleanly fitted trousers/quần lĩnh that NEVER poke out sideways through outer robes!"""
    H = skel["H"]
    thin = cfg.get("thinness", 0.0)
    w_s = 1.0 - 0.22 * thin
    # Slimmer upper thigh when tucked under a robe so there is zero hip clipping!
    top_f = 0.80 if under_robe else 1.0
    r_top = H * 0.048 * w_s * wide * top_f
    r_kn = H * 0.041 * w_s * wide
    r_bot = H * (0.066 if flare_floor else 0.035) * w_s * wide

    z_top = skel["waist"].z + 0.01 * H
    z_crotch = skel["crotch_z"] - 0.015 * H
    pelv_sc = 0.94 if under_robe else 1.03
    pelv_rings = _draped_torso_rings(
        skel, cfg,
        [z_top, (z_top + z_crotch) * 0.5, z_crotch],
        [pelv_sc, pelv_sc * 1.02, pelv_sc * 0.96], flare_bot=1.02, fold_amp=0.01
    )
    create_mesh_from_rings(f"{name}_Pelvis", pelv_rings, col, parent=parent, mat=mat, cap_start=True, cap_end=True, subsurf=1)

    for side, tag, hip, kn, an in (
        (+1, "L", skel["l_hip"], skel["l_knee"], skel["l_ankle"]),
        (-1, "R", skel["r_hip"], skel["r_knee"], skel["r_ankle"]),
    ):
        end_pt = Vector((an.x, an.y, 0.014)) if flare_floor else kn.lerp(an, length_frac)
        hip_start = hip + Vector((-side * 0.008 * H, 0.0, 0.0))
        pts = resample_polyline([hip_start, hip_start.lerp(kn, 0.5), kn, kn.lerp(end_pt, 0.5), end_pt], 9)
        rads = [
            r_top * 0.85, r_top * 0.96, r_top * 0.92, r_kn * 1.02, r_kn,
            r_kn * (1.14 if flare_floor else 0.96),
            r_bot * (0.95 if flare_floor else 1.02),
            r_bot * (1.08 if flare_floor else 1.0),
            r_bot * (1.22 if flare_floor else 0.98),
        ]
        create_tube(
            f"{name}_PantLeg_{tag}", pts, rads, col, parent=parent, mat=mat,
            segs=14, cap_start=True, cap_end=False, subsurf=1,
            fold_amp=0.08 if flare_floor else 0.028, fold_freq=6
        )

    if belt_hex:
        bmat = make_cloth_mat(f"{name}_BeltMat", belt_hex, kind="windbreaker")
        b_rings = _draped_torso_rings(skel, cfg, [z_top + 0.015 * H, z_top - 0.015 * H], [1.10, 1.10], flare_bot=1.0, fold_amp=0.0)
        create_mesh_from_rings(f"{name}_Belt", b_rings, col, parent=parent, mat=bmat, cap_start=True, cap_end=True, subsurf=1)
        buck_mat = make_metal_mat(f"{name}_Buckle", "#8D8576", roughness=0.4)
        c = skel["waist"]
        create_box_mesh(
            f"{name}_BeltBuckle",
            (c.x, c.y - 0.074 * H * w_s - cfg.get("belly", 0.0) * 0.07 * H, z_top),
            (0.042, 0.014, 0.038), col, parent=parent, mat=buck_mat
        )


def build_standing_collar(name, skel, mat, col, parent, height_frac=0.025, radius_scale=1.0):
    H = skel["H"]
    nb = skel["neck_base"]
    r = skel["head_w"] * 0.36 * radius_scale
    p0 = nb + Vector((0, 0, -0.006 * H))
    p1 = nb + Vector((0, 0, height_frac * H))
    create_tube(f"{name}_Collar", [p0, p1], [r * 1.14, r * 1.02], col, parent=parent, mat=mat, segs=16, cap_start=False, cap_end=False, subsurf=1)


def build_ao_dai_ngu_than(name, skel, cfg, mat, col, parent, hem_frac=0.22,
                          flare=1.45, collar=True, wide_sleeves=1.05,
                          rolled_sleeves=False, wax_drips=False, sash_mat=None):
    H = skel["H"]
    z_top = skel["neck_base"].z
    z_hem = H * hem_frac
    z_levels = [z_top - (z_top - z_hem) * (i / 8.0) for i in range(9)]
    widths = [1.02, 1.08, 1.08, 1.06, 1.10, 1.14, 1.20, 1.26, 1.32]
    rings = _draped_torso_rings(skel, cfg, z_levels, widths, flare_bot=flare, fold_amp=0.036, fold_freq=10)
    obj = create_mesh_from_rings(f"{name}_AoDaiBody", rings, col, parent=parent, mat=mat, cap_start=True, cap_end=False, subsurf=1)
    add_solidify(obj, thickness=0.004, offset=1.0)

    if collar:
        build_standing_collar(name, skel, mat, col, parent)

    build_sleeves(
        name, skel, cfg, mat, col, parent,
        length_frac=0.68 if rolled_sleeves else 0.94,
        wide=wide_sleeves, cuff_flare=1.18 if not rolled_sleeves else 1.0,
        rolled=rolled_sleeves
    )

    nb = skel["neck_base"]
    c_sh = skel["r_sh"]
    flap_pts = [
        Vector((0.0, nb.y - 0.062 * H, nb.z - 0.01 * H)),
        Vector((c_sh.x * 0.62, nb.y - 0.080 * H, skel["chest"].z + 0.02 * H)),
        Vector((c_sh.x * 0.85, skel["waist"].y - 0.065 * H, skel["waist"].z)),
    ]
    create_tube(f"{name}_LapelTrim", flap_pts, [0.0055, 0.0055, 0.0055], col, parent=parent, mat=mat, segs=6, subsurf=1)

    if wax_drips:
        wmat = make_wax_mat(f"{name}_HemWax")
        bottom_ring = rings[-1]
        for idx in (2, 4, 7, 17, 19, 21):
            p = bottom_ring[idx % len(bottom_ring)]
            create_sphere_mesh(f"{name}_WaxDrop_{idx}", p + Vector((0, -0.005, 0.015)), (0.011, 0.006, 0.018), col, parent=parent, mat=wmat, segs=8, rings=6)
            create_sphere_mesh(f"{name}_WaxDropB_{idx}", p + Vector((0.008, -0.005, 0.036)), (0.006, 0.004, 0.009), col, parent=parent, mat=wmat, segs=8, rings=6)

    if sash_mat:
        s_rings = _draped_torso_rings(skel, cfg, [skel["waist"].z + 0.018 * H, skel["waist"].z - 0.018 * H], [1.14, 1.14], flare_bot=1.0, fold_amp=0.01)
        create_mesh_from_rings(f"{name}_WaistSash", s_rings, col, parent=parent, mat=sash_mat, cap_start=True, cap_end=True, subsurf=1)


def build_ao_tu_than_and_yem(name, skel, cfg, outer_mat, yem_mat, pants_mat, col, parent):
    H = skel["H"]
    build_trousers(name + "_QuanLinh", skel, cfg, pants_mat, col, parent, wide=1.34, flare_floor=True, under_robe=True)

    z_top = skel["chest"].z + 0.045 * H
    z_bot = skel["pelvis"].z - 0.02 * H
    y_levels = [z_top - (z_top - z_bot) * (i / 4.0) for i in range(5)]
    y_rings = _draped_torso_rings(skel, cfg, y_levels, [0.98, 1.05, 1.04, 1.04, 1.06], flare_bot=1.02, fold_amp=0.015)
    create_mesh_from_rings(f"{name}_YemSen", y_rings, col, parent=parent, mat=yem_mat, cap_start=True, cap_end=True, subsurf=1)

    nb = skel["neck_base"]
    r_n = skel["head_w"] * 0.36
    cord_pts = [
        Vector((-skel["sh_hw"] * 0.28, nb.y - 0.058 * H, z_top - 0.015 * H)),
        Vector((-r_n * 1.04, nb.y - 0.01 * H, nb.z + 0.008 * H)),
        Vector((0.0, nb.y + r_n * 1.08, nb.z + 0.012 * H)),
        Vector((r_n * 1.04, nb.y - 0.01 * H, nb.z + 0.008 * H)),
        Vector((skel["sh_hw"] * 0.28, nb.y - 0.058 * H, z_top - 0.015 * H)),
    ]
    create_tube(f"{name}_YemTie", cord_pts, [0.0045] * len(cord_pts), col, parent=parent, mat=yem_mat, segs=6, subsurf=1)

    z_sh = skel["neck_base"].z - 0.005 * H
    z_hem = H * 0.14
    t_levels = [z_sh - (z_sh - z_hem) * (i / 8.0) for i in range(9)]
    t_widths = [1.06, 1.12, 1.14, 1.14, 1.18, 1.25, 1.33, 1.41, 1.48]
    open_rings = _draped_torso_rings(skel, cfg, t_levels, t_widths, flare_bot=1.55, fold_amp=0.055, fold_freq=10, open_front=0.45)
    _build_open_cloth_mesh(f"{name}_AoTuThan", open_rings, col, parent, outer_mat, thickness=0.004)
    build_sleeves(name + "_TuThan", skel, cfg, outer_mat, col, parent, length_frac=0.95, wide=1.10, cuff_flare=1.15)

    s_rings = _draped_torso_rings(skel, cfg, [skel["waist"].z + 0.016 * H, skel["waist"].z - 0.016 * H], [1.16, 1.16], flare_bot=1.0, fold_amp=0.015)
    create_mesh_from_rings(f"{name}_WaistBelt", s_rings, col, parent=parent, mat=yem_mat, cap_start=True, cap_end=True, subsurf=1)


def build_ao_canh_and_vay(name, skel, cfg, blouse_mat, skirt_mat, col, parent, shoulder_patch=True):
    H = skel["H"]
    z_top = skel["waist"].z + 0.015 * H
    z_hem = H * 0.095
    s_levels = [z_top - (z_top - z_hem) * (i / 7.0) for i in range(8)]
    s_widths = [1.06, 1.15, 1.24, 1.32, 1.40, 1.46, 1.52, 1.58]
    s_rings = _draped_torso_rings(skel, cfg, s_levels, s_widths, flare_bot=1.55, fold_amp=0.045, fold_freq=11)
    sk_obj = create_mesh_from_rings(f"{name}_VayDen", s_rings, col, parent=parent, mat=skirt_mat, cap_start=True, cap_end=False, subsurf=1)
    add_solidify(sk_obj, thickness=0.004, offset=1.0)

    z_sh = skel["neck_base"].z
    z_bl_hem = skel["pelvis"].z - 0.055 * H
    b_levels = [z_sh - (z_sh - z_bl_hem) * (i / 5.0) for i in range(6)]
    b_rings = _draped_torso_rings(skel, cfg, b_levels, [1.02, 1.10, 1.10, 1.08, 1.14, 1.20], flare_bot=1.18, fold_amp=0.025, fold_freq=8)
    bl_obj = create_mesh_from_rings(f"{name}_AoCanh", b_rings, col, parent=parent, mat=blouse_mat, cap_start=True, cap_end=False, subsurf=1)
    add_solidify(bl_obj, thickness=0.0035, offset=1.0)
    build_sleeves(name + "_AoCanh", skel, cfg, blouse_mat, col, parent, length_frac=0.88, wide=1.04)

    if shoulder_patch:
        pmat = make_cloth_mat(f"{name}_PatchMat", "#5B3B28", kind="cotton", worn=True)
        sh = skel["l_sh"]
        create_sphere_mesh(f"{name}_ShoulderPatch", sh + Vector((0.010, -0.010, 0.020)), (0.036, 0.032, 0.012), col, parent=parent, mat=pmat, segs=10, rings=8)


def build_ao_baba(name, skel, cfg, mat, col, parent, shoulder_towel=True):
    H = skel["H"]
    build_trousers(name + "_QuanBaBa", skel, cfg, mat, col, parent, wide=1.22, length_frac=0.96, under_robe=False)

    z_sh = skel["neck_base"].z
    z_hem = skel["pelvis"].z - 0.06 * H
    levels = [z_sh - (z_sh - z_hem) * (i / 5.0) for i in range(6)]
    rings = _draped_torso_rings(skel, cfg, levels, [1.02, 1.10, 1.12, 1.10, 1.14, 1.18], flare_bot=1.16, fold_amp=0.028)
    obj = create_mesh_from_rings(f"{name}_AoBaBa", rings, col, parent=parent, mat=mat, cap_start=True, cap_end=False, subsurf=1)
    add_solidify(obj, thickness=0.004, offset=1.0)
    build_sleeves(name + "_BaBa", skel, cfg, mat, col, parent, length_frac=0.90, wide=1.08)

    if shoulder_towel:
        tmat = make_cloth_mat(f"{name}_TowelMat", "#BDB5A6", kind="cotton", worn=True)
        rsh = skel["r_sh"]
        t_pts = [
            rsh + Vector((0.02 * H, -0.075 * H, -0.15 * H)),
            rsh + Vector((0.015 * H, -0.055 * H, -0.04 * H)),
            rsh + Vector((0.010 * H, 0.0, 0.032 * H)),
            rsh + Vector((0.015 * H, 0.068 * H, -0.05 * H)),
            rsh + Vector((0.020 * H, 0.085 * H, -0.16 * H)),
        ]
        create_tube(f"{name}_ShoulderTowel", t_pts, [(0.012, 0.044)] * len(t_pts), col, parent=parent, mat=tmat, segs=10, subsurf=1)


def build_ao_trang_thay_bay(name, skel, cfg, robe_mat, col, parent):
    H = skel["H"]
    build_trousers(name + "_Pants", skel, cfg, robe_mat, col, parent, wide=1.02, length_frac=0.96, under_robe=True)
    build_ao_dai_ngu_than(name, skel, cfg, robe_mat, col, parent, hem_frac=0.12, flare=1.24, collar=True, wide_sleeves=1.22)

    # Mandatory detail: Dây ngũ sắc THIẾU MÀU ĐỎ (4 strands ONLY: Yellow, White, Ghost-Green #3F8F63, Indigo-Black — NO RED!)
    cord_colors = [
        ("Yellow", "#D4B248", 0.016),
        ("White",  "#D8D8D2", 0.005),
        ("Green",  "#3F8F63", -0.006),
        ("Indigo", "#1C2438", -0.017),
    ]
    c = skel["waist"]
    rx = skel["hip_hw"] * 1.24
    ry = 0.086 * H
    for cname, chex, dz in cord_colors:
        cmat = make_cloth_mat(f"{name}_Cord_{cname}", chex, kind="cotton", value_scale=1.0)
        pts = [Vector((c.x + math.cos(2 * math.pi * i / 24) * rx, c.y + math.sin(2 * math.pi * i / 24) * ry, c.z + dz)) for i in range(25)]
        create_tube(f"{name}_WaistCord_{cname}", pts, [0.0065] * len(pts), col, parent=parent, mat=cmat, segs=6, subsurf=1)
        hang = [
            Vector((c.x + rx * 0.96, c.y - 0.02, c.z + dz)),
            Vector((c.x + rx * 1.06 + dz * 1.1, c.y - 0.03, c.z - 0.16 * H)),
            Vector((c.x + rx * 1.08 + dz * 1.6, c.y - 0.02, c.z - 0.30 * H)),
        ]
        create_tube(f"{name}_CordTail_{cname}", hang, [0.006, 0.0055, 0.004], col, parent=parent, mat=cmat, segs=6, subsurf=1)


def build_tattered_huyet_du(name, skel, cfg, mat, col, parent):
    """Quỷ Trùng (Hào) ONLY: Deep dried-blood maroon burial robe (#5E1017) torn wide open at chest."""
    H = skel["H"]
    dark_pants = make_cloth_mat(f"{name}_RottedPants", "#2B1D14", kind="cotton", worn=True, value_scale=0.80)
    build_trousers(name + "_RottedTrousers", skel, cfg, dark_pants, col, parent, wide=0.92, length_frac=0.84, under_robe=True)

    z_top = skel["neck_base"].z
    z_hem = H * 0.16
    levels = [z_top - (z_top - z_hem) * (i / 8.0) for i in range(9)]
    widths = [1.06, 1.14, 1.16, 1.16, 1.22, 1.28, 1.36, 1.44, 1.52]
    rings = _draped_torso_rings(skel, cfg, levels, widths, flare_bot=1.45, fold_amp=0.085, fold_freq=11, open_front=0.58, tattered=True)
    _build_open_cloth_mesh(f"{name}_AoHuyetDu", rings, col, parent, mat, thickness=0.005)
    build_sleeves(name + "_HuyetDu", skel, cfg, mat, col, parent, length_frac=0.76, wide=1.14, cuff_flare=1.24)


def build_jacket_over_tee(name, skel, cfg, jacket_mat, tee_mat, pants_mat, col, parent):
    H = skel["H"]
    build_trousers(name + "_Khaki", skel, cfg, pants_mat, col, parent, wide=1.05, length_frac=0.98)

    z_sh = skel["neck_base"].z - 0.008 * H
    z_waist = skel["pelvis"].z - 0.03 * H
    t_lv = [z_sh - (z_sh - z_waist) * (i / 4.0) for i in range(5)]
    t_rings = _draped_torso_rings(skel, cfg, t_lv, [0.98, 1.04, 1.04, 1.02, 1.04], flare_bot=1.02, fold_amp=0.015)
    create_mesh_from_rings(f"{name}_InnerTee", t_rings, col, parent=parent, mat=tee_mat, cap_start=True, cap_end=True, subsurf=1)

    z_jtop = skel["neck_base"].z + 0.008 * H
    z_jhem = skel["pelvis"].z - 0.075 * H
    j_lv = [z_jtop - (z_jtop - z_jhem) * (i / 6.0) for i in range(7)]
    j_rings = _draped_torso_rings(skel, cfg, j_lv, [1.08, 1.15, 1.16, 1.15, 1.16, 1.18, 1.20], flare_bot=1.10, fold_amp=0.025, open_front=0.38)
    _build_open_cloth_mesh(f"{name}_Windbreaker", j_rings, col, parent, jacket_mat, thickness=0.005)
    build_sleeves(name + "_Jacket", skel, cfg, jacket_mat, col, parent, length_frac=0.93, wide=1.14)

    nb = skel["neck_base"]
    hood_pts = [
        Vector((-skel["sh_hw"] * 0.55, nb.y + 0.035 * H, nb.z - 0.01 * H)),
        Vector((0.0, nb.y + 0.088 * H, nb.z - 0.035 * H)),
        Vector((skel["sh_hw"] * 0.55, nb.y + 0.035 * H, nb.z - 0.01 * H)),
    ]
    create_tube(f"{name}_JacketHoodFold", hood_pts, [0.020, 0.032, 0.020], col, parent=parent, mat=jacket_mat, segs=8, subsurf=1)


def build_shirt_and_trousers(name, skel, cfg, shirt_mat, pants_mat, col, parent,
                             short_jacket=False, belt_hex=None, collar_closed=True,
                             pant_len=0.98, pant_wide=1.06, sleeve_len=0.92, sleeve_wide=1.06,
                             oversized_tuck=False, drop_left_sh=False):
    H = skel["H"]
    build_trousers(name + "_Trousers", skel, cfg, pants_mat, col, parent, wide=pant_wide, length_frac=pant_len, belt_hex=belt_hex, under_robe=oversized_tuck or short_jacket)

    z_sh = skel["neck_base"].z
    z_hem = skel["pelvis"].z - (0.095 if oversized_tuck else (0.065 if short_jacket else 0.025)) * H
    lv = [z_sh - (z_sh - z_hem) * (i / 5.0) for i in range(6)]
    sc = 1.18 if oversized_tuck else 1.08
    rings = _draped_torso_rings(
        skel, cfg, lv, [0.98 * sc, 1.06 * sc, 1.06 * sc, 1.04 * sc, 1.08 * sc, 1.12 * sc],
        flare_bot=1.24 if oversized_tuck else 1.08, fold_amp=0.04 if oversized_tuck else 0.02,
        drop_left_sh=drop_left_sh
    )
    obj = create_mesh_from_rings(f"{name}_ShirtBody", rings, col, parent=parent, mat=shirt_mat, cap_start=True, cap_end=not short_jacket, subsurf=1)
    if short_jacket or oversized_tuck:
        add_solidify(obj, thickness=0.004, offset=1.0)
    build_sleeves(name + "_Shirt", skel, cfg, shirt_mat, col, parent, length_frac=sleeve_len, wide=sleeve_wide, loose_drop=1.18 if oversized_tuck else 1.0)

    if collar_closed:
        build_standing_collar(name + "_ShirtCollar", skel, shirt_mat, col, parent, height_frac=0.022)


def build_child_outfit(name, skel, cfg, sweater_mat, pajama_mat, scarf_mat, col, parent):
    H = skel["H"]
    build_trousers(name + "_PajamaPants", skel, cfg, pajama_mat, col, parent, wide=1.14, length_frac=0.95, under_robe=True)

    z_sh = skel["neck_base"].z
    z_hem = skel["pelvis"].z - 0.08 * H
    lv = [z_sh - (z_sh - z_hem) * (i / 5.0) for i in range(6)]
    rings = _draped_torso_rings(skel, cfg, lv, [1.02, 1.14, 1.16, 1.16, 1.20, 1.24], flare_bot=1.20, fold_amp=0.025)
    obj = create_mesh_from_rings(f"{name}_Sweater", rings, col, parent=parent, mat=sweater_mat, cap_start=True, cap_end=False, subsurf=1)
    add_solidify(obj, thickness=0.005, offset=1.0)
    build_sleeves(name + "_Sweater", skel, cfg, sweater_mat, col, parent, length_frac=0.94, wide=1.14)

    nb = skel["neck_base"]
    r = skel["head_w"] * 0.44
    sc_pts = [Vector((nb.x + math.sin(math.radians(-115 + i * (250 / 16))) * r * 1.15,
                      nb.y - math.cos(math.radians(-115 + i * (250 / 16))) * r * 1.12,
                      nb.z + 0.005 * H)) for i in range(17)]
    create_tube(f"{name}_NeckScarf", sc_pts, [0.016] * len(sc_pts), col, parent=parent, mat=scarf_mat, segs=8, subsurf=1)
    tail = [
        Vector((nb.x - r * 0.55, nb.y - r * 1.12, nb.z + 0.002 * H)),
        Vector((nb.x - r * 0.65, nb.y - r * 1.28, nb.z - 0.10 * H)),
        Vector((nb.x - r * 0.58, nb.y - r * 1.22, nb.z - 0.19 * H)),
    ]
    create_tube(f"{name}_ScarfTail", tail, [(0.010, 0.024), (0.010, 0.028), (0.006, 0.026)], col, parent=parent, mat=scarf_mat, segs=8, subsurf=1)

"""High-craft sculpted organic humanoid anatomy, expressive faces, hands, footwear, sculpted hair volumes, and birthmark builder.
Coordinate convention (Blender standard front view):
  - Character faces -Y
  - Character RIGHT = -X, Character LEFT = +X
  - UP = +Z, feet on Z = 0.0
  - BACK = +Y (so 'sau gáy lệch trái' = +Y, +X!)
"""
import math
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler
from char_core import (
    create_mesh_from_rings,
    create_tube,
    create_sphere_mesh,
    create_box_mesh,
    resample_polyline,
    set_parent_keep,
    assign_material,
    shade_smooth_obj,
    add_subsurf,
    add_solidify,
    make_eye_mat,
    make_birthmark_mat,
    make_cloth_mat,
    make_hair_mat,
    make_jade_mat,
    make_skin_mat,
    make_wood_mat,
)


def _gauss(x, mu, sigma):
    d = (x - mu) / max(1e-6, sigma)
    return math.exp(-0.5 * d * d)


def compute_skeleton(cfg):
    """Compute anatomically accurate 3D joint positions for any character height & posture."""
    H = cfg["height"]
    is_child = cfg.get("is_child", False)
    hunch = cfg.get("hunch", 0.0)
    sw_s = cfg.get("shoulder_w_scale", 1.0)
    hw_s = cfg.get("hip_w_scale", 1.0)
    arm_s = cfg.get("arm_len_scale", 1.0)
    asym = cfg.get("shoulder_asym", 0.0)
    bow = cfg.get("bow_legs", 0.0)
    limp = cfg.get("limp_left", 0.0)
    stance = cfg.get("stance_w", 1.0)
    is_demon = cfg.get("is_demon", False)

    if is_child:
        head_h = H / 5.8
    elif is_demon:
        head_h = H / 8.3
    else:
        head_h = H / 7.35

    head_w = head_h * 0.74
    head_d = head_h * 0.85

    ankle_z = H * (0.042 if not is_child else 0.048)
    knee_z = H * (0.275 if not is_child else 0.255)
    crotch_z = H * (0.480 if not is_child else 0.445)
    pelvis_z = H * (0.525 if not is_child else 0.495)
    waist_z = H * (0.610 if not is_child else 0.580)
    chest_z = H * (0.745 if not is_child else 0.715)
    shoulder_z = H * (0.818 if not is_child else 0.780)
    neck_top_z = H * (0.875 if not is_child else 0.838)
    head_center_z = H - head_h * 0.50

    pelvis_y = hunch * 0.028 * H
    waist_y = hunch * 0.045 * H
    upper_back_y = hunch * 0.095 * H
    neck_base_y = -hunch * 0.088 * H
    head_y = -hunch * 0.148 * H

    lean_x = -limp * 0.032 * H

    pelvis = Vector((lean_x, pelvis_y, pelvis_z))
    waist = Vector((lean_x * 0.7, waist_y, waist_z))
    chest = Vector((lean_x * 0.3, upper_back_y * 0.35, chest_z))
    neck_base = Vector((0.0, neck_base_y, shoulder_z + 0.014 * H))
    neck_top = Vector((0.0, (neck_base_y + head_y) * 0.5, neck_top_z))
    head_center = Vector((0.0, head_y, head_center_z))

    sh_hw = H * (0.114 if not is_child else 0.108) * sw_s
    hip_hw = H * (0.082 if not is_child else 0.080) * hw_s
    foot_hw = hip_hw * 1.06 * stance

    # Inset shoulder pivot slightly so arm blends seamlessly into torso deltoid!
    l_sh = Vector((sh_hw * 0.94, neck_base_y - 0.005 * H, shoulder_z - 0.012 * H + asym * 0.025 * H))
    r_sh = Vector((-sh_hw * 0.94, neck_base_y - 0.005 * H, shoulder_z - 0.012 * H - asym * 0.025 * H))

    l_hip = Vector((lean_x + hip_hw * 0.74, pelvis_y, crotch_z + 0.010 * H))
    r_hip = Vector((lean_x - hip_hw * 0.74, pelvis_y, crotch_z + 0.010 * H))

    bow_out = bow * 0.046 * H
    l_knee = Vector((
        l_hip.x + bow_out + limp * 0.016 * H,
        -0.018 * H - limp * 0.055 * H,
        knee_z + limp * 0.018 * H,
    ))
    r_knee = Vector((
        r_hip.x - bow_out,
        -0.014 * H,
        knee_z,
    ))

    l_ankle = Vector((
        foot_hw + limp * 0.018 * H,
        0.008 * H - limp * 0.04 * H,
        ankle_z + limp * 0.015 * H,
    ))
    r_ankle = Vector((
        -foot_hw,
        0.008 * H,
        ankle_z,
    ))

    upper_arm = H * 0.172 * arm_s
    forearm = H * 0.156 * arm_s

    def solve_arm(sh_pos, side, preset):
        s = side
        if preset == "down":
            elbow = sh_pos + Vector((s * 0.040 * H, 0.014 * H, -upper_arm * 0.96))
            wrist = elbow + Vector((s * 0.018 * H, -0.040 * H, -forearm * 0.94))
        elif preset == "rigid_down":
            elbow = sh_pos + Vector((s * 0.022 * H, 0.008 * H, -upper_arm * 0.98))
            wrist = elbow + Vector((s * 0.005 * H, -0.022 * H, -forearm * 0.97))
        elif preset == "lantern":
            elbow = sh_pos + Vector((s * 0.055 * H, -0.048 * H, -upper_arm * 0.88))
            wrist = elbow + Vector((s * 0.032 * H, -forearm * 0.86, -forearm * 0.16))
        elif preset == "lantern_high":
            elbow = sh_pos + Vector((s * 0.075 * H, -upper_arm * 0.62, -upper_arm * 0.56))
            wrist = elbow + Vector((s * 0.035 * H, -forearm * 0.78, forearm * 0.45))
        elif preset == "keys_front":
            elbow = sh_pos + Vector((s * 0.035 * H, 0.01 * H, -upper_arm * 0.94))
            wrist = elbow + Vector((-s * 0.055 * H, -forearm * 0.72, -forearm * 0.32))
        elif preset == "cane":
            elbow = sh_pos + Vector((s * 0.070 * H, -0.025 * H, -upper_arm * 0.90))
            wrist = elbow + Vector((s * 0.045 * H, -0.092 * H, -forearm * 0.72))
        elif preset == "book_hip":
            elbow = sh_pos + Vector((s * 0.048 * H, 0.018 * H, -upper_arm * 0.90))
            wrist = elbow + Vector((-s * 0.020 * H, -forearm * 0.76, -forearm * 0.14))
        elif preset == "hug_box":
            elbow = sh_pos + Vector((s * 0.058 * H, -0.035 * H, -upper_arm * 0.82))
            wrist = elbow + Vector((-s * 0.095 * H, -forearm * 0.66, forearm * 0.10))
        elif preset == "basket":
            elbow = sh_pos + Vector((s * 0.042 * H, -0.028 * H, -upper_arm * 0.88))
            wrist = elbow + Vector((-s * 0.062 * H, -forearm * 0.70, -forearm * 0.08))
        elif preset == "arrogant_tap":
            elbow = sh_pos + Vector((s * 0.052 * H, -0.028 * H, -upper_arm * 0.86))
            wrist = elbow + Vector((-s * 0.058 * H, -forearm * 0.80, forearm * 0.24))
        elif preset == "behind_back":
            elbow = sh_pos + Vector((s * 0.040 * H, 0.052 * H, -upper_arm * 0.90))
            wrist = elbow + Vector((-s * 0.068 * H, 0.060 * H, -forearm * 0.72))
        elif preset == "cough_sleeve":
            elbow = sh_pos + Vector((s * 0.030 * H, -0.055 * H, -upper_arm * 0.85))
            wrist = elbow + Vector((-s * 0.078 * H, -forearm * 0.60, forearm * 0.42))
        elif preset == "pulse_three":
            elbow = sh_pos + Vector((s * 0.048 * H, -0.038 * H, -upper_arm * 0.86))
            wrist = elbow + Vector((-s * 0.018 * H, -forearm * 0.90, forearm * 0.16))
        elif preset == "bell_raise":
            elbow = sh_pos + Vector((s * 0.052 * H, -0.038 * H, -upper_arm * 0.84))
            wrist = elbow + Vector((-s * 0.032 * H, -forearm * 0.84, forearm * 0.22))
        elif preset == "recorder":
            elbow = sh_pos + Vector((s * 0.048 * H, -0.048 * H, -upper_arm * 0.84))
            wrist = elbow + Vector((-s * 0.048 * H, -forearm * 0.74, forearm * 0.30))
        elif preset == "drawing_hold":
            elbow = sh_pos + Vector((s * 0.038 * H, -0.028 * H, -upper_arm * 0.88))
            wrist = elbow + Vector((-s * 0.052 * H, -forearm * 0.74, forearm * 0.08))
        elif preset == "horror_long":
            elbow = sh_pos + Vector((s * 0.068 * H, -0.045 * H, -upper_arm * 0.92))
            wrist = elbow + Vector((s * 0.018 * H, -0.13 * H, -forearm * 0.94))
        elif preset == "horror_chain":
            elbow = sh_pos + Vector((s * 0.078 * H, -0.020 * H, -upper_arm * 0.94))
            wrist = elbow + Vector((s * 0.045 * H, -0.085 * H, -forearm * 0.95))
        elif preset == "ghost_float":
            elbow = sh_pos + Vector((s * 0.045 * H, -0.010 * H, -upper_arm * 0.92))
            wrist = elbow + Vector((s * 0.025 * H, -0.105 * H, -forearm * 0.84))
        else:
            elbow = sh_pos + Vector((s * 0.040 * H, 0.010 * H, -upper_arm * 0.96))
            wrist = elbow + Vector((s * 0.014 * H, -0.038 * H, -forearm * 0.95))
        return elbow, wrist

    l_elbow, l_wrist = solve_arm(l_sh, +1, cfg.get("left_arm", "down"))
    r_elbow, r_wrist = solve_arm(r_sh, -1, cfg.get("right_arm", "down"))

    return {
        "H": H,
        "head_h": head_h,
        "head_w": head_w,
        "head_d": head_d,
        "pelvis": pelvis,
        "waist": waist,
        "chest": chest,
        "neck_base": neck_base,
        "neck_top": neck_top,
        "head_center": head_center,
        "l_sh": l_sh,
        "r_sh": r_sh,
        "l_elbow": l_elbow,
        "r_elbow": r_elbow,
        "l_wrist": l_wrist,
        "r_wrist": r_wrist,
        "l_hip": l_hip,
        "r_hip": r_hip,
        "l_knee": l_knee,
        "r_knee": r_knee,
        "l_ankle": l_ankle,
        "r_ankle": r_ankle,
        "sh_hw": sh_hw,
        "hip_hw": hip_hw,
        "crotch_z": crotch_z,
        "waist_z": waist_z,
        "chest_z": chest_z,
        "shoulder_z": shoulder_z,
    }


def build_sculpted_head(name, skel, face_cfg, skin_mat, col, parent):
    """Build an expressive, anatomically sculpted head with surface-accurate visible eyes, eyelids,
    eyebrows, nose, distinct sculpted lips, ears, seamless neck, and optional back-left red birthmark.
    """
    H = skel["H"]
    hh = skel["head_h"] * 0.50
    hw = skel["head_w"] * 0.50
    hd = skel["head_d"] * 0.50
    center = skel["head_center"]

    tpl = face_cfg.get("template", "neutral")
    jaw_w = face_cfg.get("jaw_w", 1.0)
    cheek_full = face_cfg.get("cheek_full", 0.0)
    chin_len = face_cfg.get("chin_len", 1.0)
    nose_len = face_cfg.get("nose_len", 1.0)
    nose_w = face_cfg.get("nose_w", 1.0)
    brow_ridge = face_cfg.get("brow_ridge", 0.55)
    mouth_smile = face_cfg.get("mouth_smile", 0.0)
    mouth_open = face_cfg.get("mouth_open", 0.0)
    droop_left_eye = face_cfg.get("droop_left_eye", 0.0)
    droop_right_eye = face_cfg.get("droop_right_eye", 0.0)
    eye_sunken = face_cfg.get("eye_sunken", 0.0)
    bloodshot = face_cfg.get("bloodshot", False)
    cloudy_right = face_cfg.get("cloudy_right", False)
    red_glow_eyes = face_cfg.get("red_glow_eyes", False)
    eye_bags = face_cfg.get("eye_bags", 0.0)
    brow_hex = face_cfg.get("brow_hex", "#181412")
    brow_thick = face_cfg.get("brow_thick", 1.0)
    brow_angle = face_cfg.get("brow_angle", 0.0)
    lip_hex = face_cfg.get("lip_hex", None)
    stitched_lips = face_cfg.get("stitched_lips", False)
    unblinking = face_cfg.get("unblinking", False)
    head_rot = Euler((
        math.radians(face_cfg.get("pitch_deg", 0.0)),
        math.radians(face_cfg.get("roll_deg", 0.0)),
        math.radians(face_cfg.get("yaw_deg", 0.0)),
    ), 'XYZ').to_matrix()

    if tpl == "twin_hao_tin":
        jaw_w *= 0.88
        nose_len *= 1.12
        nose_w *= 0.86
        chin_len *= 1.04
        brow_ridge = max(brow_ridge, 0.60)
    elif tpl == "father_son_hung_minh":
        jaw_w *= 0.95
        nose_len *= 1.05
        brow_thick = max(brow_thick, 1.50)
        brow_ridge = max(brow_ridge, 0.78)
    elif tpl == "patriarch":
        jaw_w *= 1.20
        nose_w *= 1.15
        cheek_full += 0.35
    elif tpl == "woman_oval":
        jaw_w *= 0.78
        nose_w *= 0.82
        brow_ridge *= 0.45
    elif tpl == "girl_round":
        jaw_w *= 0.88
        cheek_full += 0.38
        nose_w *= 0.85
        brow_ridge *= 0.38
    elif tpl == "child_round":
        jaw_w *= 0.86
        cheek_full += 0.45
        nose_len *= 0.78
        nose_w *= 0.80
        brow_ridge *= 0.25
    elif tpl == "gaunt_monk":
        jaw_w *= 0.80
        cheek_full -= 0.78
        eye_sunken = max(eye_sunken, 0.85)
        brow_ridge = max(brow_ridge, 0.88)
    elif tpl == "stocky_warden":
        jaw_w *= 1.16
        cheek_full += 0.30
        nose_w *= 1.22
        brow_ridge = max(brow_ridge, 0.82)
    elif tpl == "demon_hao":
        jaw_w *= 0.82
        cheek_full -= 0.82
        chin_len *= 1.22
        eye_sunken = 1.0
        mouth_open = 0.82
        red_glow_eyes = True

    def eval_head_local(phi, th):
        """Exact parametric surface of sculpted head — used both for mesh and exact feature placement!"""
        sp, cp = math.sin(phi), math.cos(phi)
        sx, cy = math.sin(th), math.cos(th)
        x = sx * sp * hw
        y = -cy * sp * hd
        z = cp * hh
        front = max(0.0, cy)

        if cp < 0.0:
            t_lower = -cp
            taper = 1.0 - t_lower * (0.36 - 0.15 * (jaw_w - 1.0))
            x *= max(0.42, taper)
            # Smooth rounded chin (never a sharp cone tip!)
            z -= (t_lower * t_lower * (1.0 - 0.35 * t_lower)) * hh * 0.08 * chin_len
            if front > 0.2:
                y -= _gauss(cp, -0.78, 0.22) * _gauss(sx, 0.0, 0.30) * hd * 0.12 * front
        else:
            if cy < 0.0:
                y += (-cy) * _gauss(cp, 0.12, 0.42) * hd * 0.14

        jaw_b = _gauss(cp, -0.46, 0.18) * _gauss(abs(sx), 0.72, 0.22) * max(0.0, cy + 0.35)
        x += math.copysign(jaw_b * hw * 0.16 * jaw_w, x)

        if front > 0.1:
            cheek_arch = _gauss(cp, -0.08, 0.16) * _gauss(abs(sx), 0.56, 0.22) * front
            y -= cheek_arch * hd * (0.10 + 0.06 * cheek_full)
            x += math.copysign(cheek_arch * hw * (0.07 + 0.05 * cheek_full), x)
            malar = _gauss(cp, -0.32, 0.16) * _gauss(abs(sx), 0.48, 0.22) * front
            y += malar * hd * (-cheek_full * 0.13)
            x -= math.copysign(malar * hw * (-cheek_full * 0.09), x)

        if front > 0.3:
            brow_b = _gauss(cp, 0.22, 0.075) * _gauss(abs(sx), 0.28, 0.28) * front
            y -= brow_b * hd * (0.10 * brow_ridge)

        # Deep concave eye sockets so recessed eyeballs sit naturally behind sculpted almond eyelids!
        if front > 0.35:
            socket = _gauss(cp, 0.06, 0.095) * _gauss(abs(sx), 0.33, 0.145) * front
            y += socket * hd * (0.34 + 0.14 * eye_sunken)
            if eye_bags > 0.0:
                bag = _gauss(cp, -0.05, 0.04) * _gauss(abs(sx), 0.32, 0.11) * front
                y -= bag * hd * 0.05 * eye_bags

        if front > 0.50:
            bridge = _gauss(sx, 0.0, 0.095 * nose_w) * _gauss(cp, -0.02, 0.14) * front
            tip = _gauss(sx, 0.0, 0.105 * nose_w) * _gauss(cp, -0.18, 0.070) * front
            wings = _gauss(abs(sx), 0.11 * nose_w, 0.052) * _gauss(cp, -0.20, 0.052) * front
            y -= (bridge * 0.18 + tip * 0.30 + wings * 0.11) * hd * nose_len
            z -= tip * hh * 0.04 * nose_len

        if front > 0.45:
            corner_z = mouth_smile * 0.055 * (abs(sx) / 0.25)
            mouth_c = -0.43 + corner_z
            lip_mask = _gauss(sx, 0.0, 0.22) * front
            upper_lip = _gauss(cp, mouth_c + 0.050, 0.040) * lip_mask
            lower_lip = _gauss(cp, mouth_c - 0.052, 0.044) * lip_mask
            mouth_crease = _gauss(cp, mouth_c, 0.022 + 0.06 * mouth_open) * _gauss(sx, 0.0, 0.19) * front
            y -= (upper_lip * 0.12 + lower_lip * 0.11) * hd
            y += mouth_crease * hd * (0.10 + 0.30 * mouth_open)

        temple = _gauss(cp, 0.20, 0.16) * _gauss(abs(sx), 0.90, 0.14)
        x -= math.copysign(temple * hw * 0.06, x)
        return Vector((x, y, z))

    def hl(v):
        return center + (head_rot @ Vector(v))

    n_u, n_v = 40, 30
    mesh = bpy.data.meshes.new(f"{name}_Head")
    bm = bmesh.new()
    grid = []
    for iv in range(1, n_v):
        phi = math.pi * iv / n_v
        ring = [bm.verts.new(hl(eval_head_local(phi, 2.0 * math.pi * iu / n_u))) for iu in range(n_u)]
        grid.append(ring)

    v_top = bm.verts.new(hl((0, 0, hh)))
    v_bot = bm.verts.new(hl((0, -hd * 0.02, -hh * (0.98 + 0.05 * chin_len))))
    for iu in range(n_u):
        iun = (iu + 1) % n_u
        bm.faces.new((v_top, grid[0][iu], grid[0][iun]))
        bm.faces.new((v_bot, grid[-1][iun], grid[-1][iu]))
    for iv in range(len(grid) - 1):
        for iu in range(n_u):
            iun = (iu + 1) % n_u
            bm.faces.new((grid[iv][iu], grid[iv + 1][iu], grid[iv + 1][iun], grid[iv][iun]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    head_obj = bpy.data.objects.new(f"{name}_Head", mesh)
    col.objects.link(head_obj)
    set_parent_keep(head_obj, parent)
    assign_material(head_obj, skin_mat)
    shade_smooth_obj(head_obj)
    add_subsurf(head_obj, levels=1, render_levels=2)

    # --- Ears ---
    for side, tag in ((+1, "L"), (-1, "R")):
        ear_c = hl((side * hw * 0.96, hd * 0.05, -hh * 0.02))
        ear_eul = (head_rot @ Euler((0.0, side * -0.15, side * 0.25), 'XYZ').to_matrix()).to_euler()
        create_sphere_mesh(
            f"{name}_Ear_{tag}", ear_c,
            (hw * 0.13, hd * 0.20, hh * 0.24),
            col, parent=parent, mat=skin_mat, segs=12, rings=8, rot_euler=ear_eul
        )

    # --- Surface-Exact Recessed Eyeballs & Almond-Shaped Sculpted Eyelids ---
    eye_phi = math.acos(0.06)
    eye_th = math.asin(0.33)
    eye_r = hw * (0.148 if not face_cfg.get("is_child") else 0.168)

    eye_mat_l = make_eye_mat(
        f"{name}_EyeMat_L", eye_r=eye_r,
        iris_hex=face_cfg.get("iris_hex", "#2A180E"),
        bloodshot=bloodshot, cloudy=False, red_glow=red_glow_eyes,
    )
    eye_mat_r = (
        make_eye_mat(f"{name}_EyeMat_R", eye_r=eye_r, iris_hex=face_cfg.get("iris_hex", "#2A180E"),
                     bloodshot=bloodshot, cloudy=True, red_glow=red_glow_eyes)
        if cloudy_right else eye_mat_l
    )
    lash_mat = make_hair_mat(f"{name}_LashMat", "#14100E")
    brow_mat = make_hair_mat(f"{name}_BrowMat", brow_hex)

    for side, tag, emat, droop in (
        (+1, "L", eye_mat_l, droop_left_eye),
        (-1, "R", eye_mat_r, droop_right_eye),
    ):
        surf = eval_head_local(eye_phi, side * eye_th)
        # Sweet-spot eye depth accounting for eye_sunken so sunken/tired eyes stay crisp & expressive!
        eball_local = Vector((surf.x, surf.y - eye_r * (0.20 + 0.14 * eye_sunken), surf.z))
        emesh = bpy.data.meshes.new(f"{name}_Eye_{tag}")
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=14, radius=eye_r)
        bm.to_mesh(emesh)
        bm.free()
        eobj = bpy.data.objects.new(f"{name}_Eye_{tag}", emesh)
        col.objects.link(eobj)
        eobj.location = hl(eball_local)
        eobj.rotation_euler = head_rot.to_euler()
        set_parent_keep(eobj, parent)
        assign_material(eobj, emat)
        shade_smooth_obj(eobj)

        # Almond-shaped upper eyelid hood covering upper ~32% of eyeball (crisp, natural, never buried!)
        ey = eball_local.y
        ex = eball_local.x
        ez = eball_local.z
        lid_lift = eye_r * (0.72 if unblinking else (0.42 - 0.68 * droop))
        u_pts = [
            hl((ex - side * eye_r * 1.10, ey - eye_r * 0.15, ez + eye_r * 0.02)),
            hl((ex - side * eye_r * 0.35, ey - eye_r * 0.88, ez + lid_lift + eye_r * 0.16)),
            hl((ex + side * eye_r * 0.45, ey - eye_r * 0.84, ez + lid_lift + eye_r * 0.12)),
            hl((ex + side * eye_r * 1.12, ey - eye_r * 0.08, ez - eye_r * 0.02)),
        ]
        create_tube(
            f"{name}_UpperLid_{tag}", u_pts,
            [eye_r * 0.16, eye_r * (0.30 + 0.34 * droop), eye_r * (0.28 + 0.30 * droop), eye_r * 0.15],
            col, parent=parent, mat=skin_mat, segs=8, subsurf=1
        )
        # Crisp dark upper eyelash rim right along upper lid edge
        lash_pts = [
            hl((ex - side * eye_r * 1.00, ey - eye_r * 0.35, ez + eye_r * 0.00)),
            hl((ex, ey - eye_r * 1.02, ez + lid_lift - eye_r * 0.04)),
            hl((ex + side * eye_r * 1.02, ey - eye_r * 0.28, ez - eye_r * 0.04)),
        ]
        create_tube(
            f"{name}_Lash_{tag}", lash_pts,
            [eye_r * 0.07, eye_r * 0.12, eye_r * 0.07],
            col, parent=parent, mat=lash_mat, segs=6, subsurf=1
        )
        # Subtle lower eyelid rim framing bottom ~22% of eyeball
        l_pts = [
            hl((ex - side * eye_r * 1.00, ey - eye_r * 0.18, ez - eye_r * 0.06)),
            hl((ex, ey - eye_r * 0.88, ez - eye_r * 0.46)),
            hl((ex + side * eye_r * 1.02, ey - eye_r * 0.14, ez - eye_r * 0.08)),
        ]
        create_tube(
            f"{name}_LowerLid_{tag}", l_pts,
            [eye_r * 0.14, eye_r * 0.24, eye_r * 0.14],
            col, parent=parent, mat=skin_mat, segs=8, subsurf=1
        )

        # Eyebrows placed cleanly ON the brow ridge surface (never buried!)
        if brow_thick > 0.01:
            b_inner = eval_head_local(math.acos(0.20 - brow_angle * 0.05), side * math.asin(0.14))
            b_mid = eval_head_local(math.acos(0.24), side * math.asin(0.35))
            b_outer = eval_head_local(math.acos(0.21 + brow_angle * 0.03), side * math.asin(0.54))
            bpts = [
                hl((b_inner.x, b_inner.y - 0.0028, b_inner.z)),
                hl((b_mid.x, b_mid.y - 0.0032, b_mid.z)),
                hl((b_outer.x, b_outer.y - 0.0025, b_outer.z)),
            ]
            br = eye_r * 0.23 * brow_thick
            create_tube(f"{name}_Brow_{tag}", bpts, [br * 0.90, br * 1.05, br * 0.55], col, parent=parent, mat=brow_mat, segs=6, subsurf=1)

    # --- Surface-Exact Sculpted Lips, Mouth Line, or Stitches ---
    m_mid = eval_head_local(math.acos(-0.42), 0.0)
    m_l = eval_head_local(math.acos(-0.42 + mouth_smile * 0.055), math.asin(0.28))
    m_r = eval_head_local(math.acos(-0.42 + mouth_smile * 0.055), -math.asin(0.28))

    if stitched_lips:
        # Subtle dark mouth line + neat crimson thread stitches (Ông Đồ Cẩn)
        line_mat = make_cloth_mat(f"{name}_MouthLine", "#3C2826", kind="cotton")
        create_tube(f"{name}_MouthCrease", [hl(m_r), hl((m_mid.x, m_mid.y - 0.002, m_mid.z)), hl(m_l)], [0.0018, 0.0024, 0.0018], col, parent=parent, mat=line_mat, segs=6, subsurf=1)
        thread_mat = make_cloth_mat(f"{name}_RedThread", "#B3202A", kind="cotton")
        for k in (-2, -1, 0, 1, 2):
            th_k = math.asin(k * 0.085)
            sp = eval_head_local(math.acos(-0.43), th_k)
            p0 = hl((sp.x, sp.y - 0.004, sp.z + hh * 0.062))
            p1 = hl((sp.x, sp.y - 0.004, sp.z - hh * 0.062))
            create_tube(f"{name}_LipThread_{k}", [p0, p1], [0.0017, 0.0017], col, parent=parent, mat=thread_mat, segs=6, subsurf=0)
    elif mouth_open > 0.25:
        earth_mat = make_cloth_mat(f"{name}_MawEarth", "#241710", kind="cotton")
        create_sphere_mesh(
            f"{name}_MouthCavity", hl((m_mid.x, m_mid.y + 0.004, m_mid.z)),
            (hw * 0.26, hd * 0.14, hh * 0.13 * mouth_open),
            col, parent=parent, mat=earth_mat, segs=12, rings=8
        )
    else:
        l_col = lip_hex or ("#8F8880" if face_cfg.get("ghost", False) else "#AE7669")
        lmat = make_skin_mat(f"{name}_LipMat", l_col, ghost=face_cfg.get("ghost", False))
        crease_mat = make_cloth_mat(f"{name}_MouthCreaseMat", "#4D2F2A", kind="cotton")
        # Upper & lower lip curves sitting flush on face surface
        u_lip = [
            hl((m_r.x, m_r.y - 0.001, m_r.z)),
            hl((-hw * 0.06, m_mid.y - 0.0045, m_mid.z + hh * 0.036)),
            hl((0.0, m_mid.y - 0.0038, m_mid.z + hh * 0.028)),
            hl((hw * 0.06, m_mid.y - 0.0045, m_mid.z + hh * 0.036)),
            hl((m_l.x, m_l.y - 0.001, m_l.z)),
        ]
        l_lip = [
            hl((m_r.x, m_r.y - 0.001, m_r.z)),
            hl((0.0, m_mid.y - 0.0048, m_mid.z - hh * 0.040)),
            hl((m_l.x, m_l.y - 0.001, m_l.z)),
        ]
        cr_pts = [
            hl((m_r.x, m_r.y - 0.002, m_r.z)),
            hl((0.0, m_mid.y - 0.0042, m_mid.z - hh * 0.004)),
            hl((m_l.x, m_l.y - 0.002, m_l.z)),
        ]
        create_tube(f"{name}_UpperLip", u_lip, [hh * 0.018, hh * 0.032, hh * 0.028, hh * 0.032, hh * 0.018], col, parent=parent, mat=lmat, segs=6, subsurf=1)
        create_tube(f"{name}_LowerLip", l_lip, [hh * 0.018, hh * 0.036, hh * 0.018], col, parent=parent, mat=lmat, segs=6, subsurf=1)
        create_tube(f"{name}_MouthLine", cr_pts, [hh * 0.008, hh * 0.012, hh * 0.008], col, parent=parent, mat=crease_mat, segs=5, subsurf=1)

    # --- Seamless Sculpted Neck (flowing deeply into skull & trapezius with ZERO shelf!) ---
    neck_r_top = hw * 0.56
    neck_r_bot = hw * 0.72
    neck_pts = [
        skel["neck_base"] + Vector((0, 0, -0.025 * H)),
        skel["neck_base"] + Vector((0, 0, 0.010 * H)),
        skel["neck_top"],
        center + (head_rot @ Vector((0, hd * 0.14, -hh * 0.22))),
    ]
    create_tube(
        f"{name}_Neck", neck_pts,
        [(neck_r_bot * 1.15, neck_r_bot * 1.38), (neck_r_bot * 0.96, neck_r_bot * 1.02),
         (neck_r_top, neck_r_top * 0.98), (neck_r_top * 0.92, neck_r_top * 0.92)],
        col, parent=parent, mat=skin_mat, segs=14, cap_start=True, cap_end=True, subsurf=1
    )

    if face_cfg.get("has_birthmark", False):
        add_birthmark_bot_do(name, skel, neck_r_bot, neck_r_top, col, parent)

    return head_obj, hl


def add_birthmark_bot_do(name, skel, neck_r_bot, neck_r_top, col, parent):
    """Exact signature red teardrop birthmark: back of neck (+Y), offset to LEFT (+X), flush OUTSIDE skin!"""
    bm_mat = make_birthmark_mat()
    # Place 62% up the neck (above shirt collar, below hairline!)
    t = 0.62
    n_pos = skel["neck_base"].lerp(skel["neck_top"], t)
    r_here = (neck_r_bot * (1.0 - t) + neck_r_top * t) * 1.07
    ang = math.radians(32.0)  # +X (left), +Y (back)
    surf = Vector((math.sin(ang) * r_here, math.cos(ang) * r_here, 0.0))
    p_top = n_pos + surf + Vector((0.0, 0.001, 0.015))
    p_mid = n_pos + surf + Vector((0.002, 0.003, 0.001))
    p_bot = n_pos + surf + Vector((0.005, 0.002, -0.014))
    create_tube(
        f"{name}_BotDo_Birthmark",
        [p_top, p_mid, p_bot],
        [(0.0025, 0.0018), (0.0082, 0.0032), (0.0022, 0.0016)],
        col, parent=parent, mat=bm_mat, segs=10, subsurf=1
    )


def build_torso_and_limbs(name, skel, cfg, skin_mat, col, parent):
    """Build smooth continuous sculpted torso, arms, articulated 5-finger hands, legs, and footwear."""
    H = skel["H"]
    is_child = cfg.get("is_child", False)
    belly = cfg.get("belly", 0.0)
    thin = cfg.get("thinness", 0.0)
    female = cfg.get("female", False)
    bust = 0.018 * H if (female and not is_child) else 0.0

    sh_hw = skel["sh_hw"]
    hip_hw = skel["hip_hw"]
    w_s = 1.0 - 0.24 * thin

    # Continuous sculpted torso with natural trapezius slope down into shoulders!
    spine_pts = [
        skel["pelvis"] + Vector((0, 0, -0.068 * H)),
        skel["pelvis"],
        skel["waist"],
        (skel["waist"] + skel["chest"]) * 0.5,
        skel["chest"],
        skel["neck_base"] + Vector((0, 0, -0.025 * H)),
        skel["neck_base"] + Vector((0, 0, 0.005 * H)),
    ]
    torso_segs = 18
    rings = []
    sections = [
        (hip_hw * 0.86 * w_s, 0.044 * H * w_s, 0.052 * H * w_s),
        (hip_hw * 1.02 * w_s, 0.056 * H * w_s + belly * 0.04 * H, 0.062 * H * w_s),
        (hip_hw * (0.80 if female else 0.90) * w_s + belly * 0.04 * H,
         0.050 * H * w_s + belly * 0.068 * H, 0.052 * H * w_s),
        (sh_hw * 0.86 * w_s + belly * 0.025 * H,
         0.058 * H * w_s + belly * 0.045 * H + bust * 0.5, 0.058 * H * w_s),
        (sh_hw * 0.96 * w_s,
         0.062 * H * w_s + bust, 0.062 * H * w_s + cfg.get("hunch", 0.0) * 0.028 * H),
        (sh_hw * 0.72 * w_s, 0.046 * H * w_s, 0.050 * H * w_s),
        (skel["head_w"] * 0.42, 0.036 * H * w_s, 0.040 * H * w_s),
    ]
    for pt, (rx, fy, by) in zip(spine_pts, sections):
        ring = []
        for j in range(torso_segs):
            ang = 2.0 * math.pi * j / torso_segs
            ca, sa = math.cos(ang), math.sin(ang)
            ry = fy if sa < 0 else by
            ring.append(Vector((pt.x + ca * rx, pt.y + sa * ry, pt.z)))
        rings.append(ring)
    create_mesh_from_rings(f"{name}_Torso", rings, col, parent=parent, mat=skin_mat, subsurf=1)

    # Arms (tapered smoothly into deltoid) + Articulated Hands
    arm_r_sh = H * 0.027 * w_s
    arm_r_el = H * 0.021 * w_s
    arm_r_wr = H * 0.016 * w_s
    hand_scale = H / 1.72

    for side, tag, sh, el, wr in (
        (+1, "L", skel["l_sh"], skel["l_elbow"], skel["l_wrist"]),
        (-1, "R", skel["r_sh"], skel["r_elbow"], skel["r_wrist"]),
    ):
        # Start arm inside upper-chest deltoid socket so there's zero floating cap!
        sh_in = sh + Vector((-side * 0.018 * H, 0.0, -0.005 * H))
        arm_pts = resample_polyline([sh_in, sh, (sh + el) * 0.5, el, (el + wr) * 0.5, wr], 9)
        arm_rads = [
            arm_r_sh * 0.85, arm_r_sh * 1.05, arm_r_sh * 0.96, arm_r_sh * 0.88,
            arm_r_el * 1.00, arm_r_el * 0.94, arm_r_el * 0.88, arm_r_wr * 1.04, arm_r_wr,
        ]
        create_tube(f"{name}_Arm_{tag}", arm_pts, arm_rads, col, parent=parent, mat=skin_mat, segs=10, subsurf=1)
        hand_dir = (wr - el).normalized()
        build_hand(f"{name}_Hand_{tag}", wr, hand_dir, side, hand_scale, skin_mat, col, parent, cfg)

    # Legs (inset cleanly under pelvis!)
    leg_r_top = H * 0.042 * w_s
    leg_r_kn = H * 0.030 * w_s
    leg_r_cf = H * 0.031 * w_s
    leg_r_an = H * 0.021 * w_s

    for side, tag, hip, kn, an in (
        (+1, "L", skel["l_hip"], skel["l_knee"], skel["l_ankle"]),
        (-1, "R", skel["r_hip"], skel["r_knee"], skel["r_ankle"]),
    ):
        leg_pts = resample_polyline([hip, (hip + kn) * 0.5, kn, (kn + an) * 0.5, an], 8)
        leg_rads = [
            leg_r_top * 0.96, leg_r_top * 0.90, leg_r_top * 0.80, leg_r_kn,
            leg_r_cf, leg_r_cf * 0.86, leg_r_an * 1.08, leg_r_an,
        ]
        create_tube(f"{name}_Leg_{tag}", leg_pts, leg_rads, col, parent=parent, mat=skin_mat, segs=10, subsurf=1)
        build_footwear(
            f"{name}_Foot_{tag}", an, side, H,
            cfg.get("footwear", "bare"), cfg.get("footwear_hex", "#2A2420"),
            skin_mat, col, parent
        )


def build_hand(name, wrist, fwd, side, scale, skin_mat, col, parent, cfg):
    """Build sculpted palm + 5 distinct fingers with jade ring, long pinky nail, red-dyed fingertips, or pulse gesture."""
    up_ref = Vector((0, 0, 1)) if abs(fwd.z) < 0.9 else Vector((0, -1, 0))
    palm_side = fwd.cross(up_ref).normalized() * side
    palm_norm = palm_side.cross(fwd).normalized()

    palm_len = 0.080 * scale
    palm_w = 0.036 * scale
    palm_t = 0.013 * scale

    p0 = wrist
    p1 = wrist + fwd * (palm_len * 0.55)
    p2 = wrist + fwd * palm_len
    create_tube(
        f"{name}_Palm", [p0, p1, p2],
        [(palm_t * 1.05, palm_w * 0.72), (palm_t, palm_w), (palm_t * 0.82, palm_w * 0.96)],
        col, parent=parent, mat=skin_mat, segs=10, subsurf=1
    )

    curl = cfg.get("hand_curl", 0.35)
    is_pulse = cfg.get("pulse_hand", False) and (side == -1)
    long_pinky = cfg.get("long_pinky_nail", False)
    jade_ring = cfg.get("jade_ring", False) and (side == -1)
    red_tips = cfg.get("red_fingertips", False)
    demon_claws = cfg.get("is_demon", False)

    red_mat = make_skin_mat(f"{name}_RedDye", "#8E1C24", ghost=True) if red_tips else None
    nail_mat = make_skin_mat(f"{name}_Nail", "#D6CBB8" if not demon_claws else "#3A2B1F", ghost=demon_claws)

    f_specs = [
        ("Index",  +0.78, 0.066, 0.0068),
        ("Middle", +0.26, 0.074, 0.0072),
        ("Ring",   -0.26, 0.068, 0.0066),
        ("Pinky",  -0.78, 0.055, 0.0060),
    ]
    for fname, lat, flen, frad in f_specs:
        flen *= scale * (1.28 if demon_claws else 1.0)
        frad *= scale
        f_curl = 0.14 if (is_pulse and fname != "Pinky") else (0.85 if is_pulse else curl)
        base = p2 + palm_side * (lat * palm_w * 0.88)
        knuckle = base + fwd * (flen * 0.45) + palm_norm * (-flen * 0.12 * f_curl)
        mid = knuckle + fwd * (flen * 0.34) + palm_norm * (-flen * 0.34 * f_curl)
        tip = mid + fwd * (flen * 0.24) + palm_norm * (-flen * 0.46 * f_curl)

        create_tube(
            f"{name}_{fname}", [base, knuckle, mid, tip],
            [frad, frad * 0.92, frad * 0.82, frad * 0.65],
            col, parent=parent, mat=skin_mat, segs=6, subsurf=1
        )
        if red_tips:
            create_tube(f"{name}_{fname}_Dye", [mid, tip], [frad * 0.88, frad * 0.72], col, parent=parent, mat=red_mat, segs=6, subsurf=0)
        if jade_ring and fname == "Ring":
            jmat = make_jade_mat(f"{name}_JadeRingMat", "#5F9E7D")
            ring_pos = base + (knuckle - base) * 0.42
            r_dir = (knuckle - base).normalized()
            create_tube(f"{name}_JadeRing", [ring_pos - r_dir * 0.004 * scale, ring_pos + r_dir * 0.004 * scale],
                        [frad * 1.48, frad * 1.48], col, parent=parent, mat=jmat, segs=12, subsurf=1)
        if long_pinky and fname == "Pinky":
            ndir = (tip - mid).normalized()
            nail_len = 0.026 * scale
            create_tube(
                f"{name}_LongPinkyNail",
                [tip, tip + ndir * (nail_len * 0.6), tip + ndir * nail_len],
                [(frad * 0.32, frad * 0.58), (frad * 0.24, frad * 0.42), (frad * 0.10, frad * 0.16)],
                col, parent=parent, mat=nail_mat, segs=6, subsurf=1
            )

    t_base = p1 + palm_side * (palm_w * 0.95) + palm_norm * (-palm_t * 0.25)
    t_mid = t_base + fwd * (0.030 * scale) + palm_side * (0.018 * scale) + palm_norm * (-0.012 * scale)
    t_tip = t_mid + fwd * (0.024 * scale) + palm_side * (0.006 * scale) + palm_norm * (-0.014 * scale)
    create_tube(f"{name}_Thumb", [t_base, t_mid, t_tip], [0.0084 * scale, 0.0074 * scale, 0.0060 * scale], col, parent=parent, mat=skin_mat, segs=6, subsurf=1)


def build_footwear(name, ankle, side, H, kind, hex_color, skin_mat, col, parent):
    foot_l = H * 0.145
    foot_w = H * 0.046
    heel_y = ankle.y + H * 0.028
    toe_y = ankle.y - foot_l * 0.78
    mid_y = (heel_y + toe_y) * 0.5
    splay = side * 0.010 * H

    if kind == "bare":
        pts = [
            Vector((ankle.x, heel_y, H * 0.021)),
            Vector((ankle.x + splay * 0.4, mid_y, H * 0.019)),
            Vector((ankle.x + splay, toe_y, H * 0.012)),
        ]
        create_tube(name, pts, [(H * 0.021, foot_w * 0.72), (H * 0.019, foot_w * 0.88), (H * 0.012, foot_w * 0.92)],
                    col, parent=parent, mat=skin_mat, segs=10, subsurf=1)
    elif kind == "clogs":
        wmat = make_wood_mat(f"{name}_ClogWood", hex_color or "#A9773F", roughness=0.65)
        strap_mat = make_cloth_mat(f"{name}_ClogStrap", "#1E1A18", kind="cotton")
        pts = [
            Vector((ankle.x, heel_y, H * 0.046)),
            Vector((ankle.x + splay * 0.5, mid_y, H * 0.044)),
            Vector((ankle.x + splay, toe_y, H * 0.038)),
        ]
        create_tube(name + "_BareFoot", pts, [(H * 0.017, foot_w * 0.68), (H * 0.016, foot_w * 0.82), (H * 0.012, foot_w * 0.84)],
                    col, parent=parent, mat=skin_mat, segs=8, subsurf=1)
        # Flat wooden clog sole plank resting cleanly UNDER bare foot!
        create_box_mesh(name + "_ClogTop", (ankle.x + splay * 0.45, mid_y, H * 0.025), (foot_w * 2.0, foot_l * 0.96, H * 0.011), col, parent=parent, mat=wmat, bevel=0.003)
        create_box_mesh(name + "_StiltHeel", (ankle.x, heel_y - 0.015, H * 0.010), (foot_w * 1.8, 0.030, H * 0.020), col, parent=parent, mat=wmat)
        create_box_mesh(name + "_StiltToe", (ankle.x + splay * 0.7, toe_y + 0.038, H * 0.010), (foot_w * 1.8, 0.028, H * 0.020), col, parent=parent, mat=wmat)
        s_pts = [
            Vector((ankle.x - foot_w * 0.92, mid_y, H * 0.028)),
            Vector((ankle.x + splay * 0.5, mid_y - 0.01, H * 0.064)),
            Vector((ankle.x + foot_w * 0.92, mid_y, H * 0.028)),
        ]
        create_tube(name + "_Strap", s_pts, [0.007, 0.009, 0.007], col, parent=parent, mat=strap_mat, segs=6, subsurf=1)
    elif kind == "sneakers":
        smat = make_cloth_mat(f"{name}_SneakerMat", hex_color or "#3E3B36", kind="windbreaker", dirt_hex="#3E3224", dirt_amt=0.55)
        sole_mat = make_cloth_mat(f"{name}_SoleMat", "#524B42", kind="cotton")
        pts = [
            Vector((ankle.x, heel_y + 0.008, H * 0.029)),
            Vector((ankle.x + splay * 0.4, mid_y, H * 0.031)),
            Vector((ankle.x + splay, toe_y - 0.008, H * 0.021)),
        ]
        create_tube(name, pts, [(H * 0.027, foot_w * 0.95), (H * 0.027, foot_w * 1.04), (H * 0.019, foot_w * 0.94)],
                    col, parent=parent, mat=smat, segs=10, subsurf=1)
        sole_pts = [Vector((ankle.x, heel_y + 0.010, H * 0.009)), Vector((ankle.x + splay, toe_y - 0.010, H * 0.009))]
        create_tube(name + "_Sole", sole_pts, [(H * 0.009, foot_w * 1.06), (H * 0.009, foot_w * 1.02)], col, parent=parent, mat=sole_mat, segs=8, subsurf=0)
    else:
        fmat = make_cloth_mat(f"{name}_ShoeMat", hex_color or "#222020", kind="cotton", worn=True)
        pts = [
            Vector((ankle.x, heel_y + 0.005, H * 0.023)),
            Vector((ankle.x + splay * 0.4, mid_y, H * 0.023)),
            Vector((ankle.x + splay, toe_y - 0.005, H * 0.015)),
        ]
        create_tube(name, pts, [(H * 0.022, foot_w * 0.88), (H * 0.022, foot_w * 0.95), (H * 0.015, foot_w * 0.85)],
                    col, parent=parent, mat=fmat, segs=10, subsurf=1)


# ---------------------------------------------------------------------------
# SCULPTED HAIR VOLUMES, HEADWEAR & BEARDS (NO STIFF SPAGHETTI STICKS!)
# ---------------------------------------------------------------------------

def build_hair(name, skel, hl, style, hex_color, col, parent, salt_pepper=False, wet=False, glossy=False):
    """Sculpt natural, cohesive hair volumes framing faces cleanly without blocking eyes."""
    hh = skel["head_h"] * 0.50
    hw = skel["head_w"] * 0.50
    hd = skel["head_d"] * 0.50
    hmat = make_hair_mat(f"{name}_HairMat", hex_color, glossy=glossy, wet=wet, salt_pepper=salt_pepper)

    if style == "bald":
        return

    def add_skull_cap(r_scale=1.08, mat=hmat, suffix="HairCap", back_drop=0.22):
        mesh = bpy.data.meshes.new(f"{name}_{suffix}")
        bm = bmesh.new()
        n_u, n_v = 32, 16
        grid = []
        for iv in range(1, n_v + 1):
            t = iv / n_v
            ring = []
            for iu in range(n_u):
                th = 2.0 * math.pi * iu / n_u
                sx, cy = math.sin(th), math.cos(th)
                front = max(0.0, cy)
                max_phi = math.pi * (0.48 - 0.14 * front + back_drop * max(0.0, -cy))
                phi = max_phi * t
                sp, cp = math.sin(phi), math.cos(phi)
                x = sx * sp * hw * r_scale
                y = -cy * sp * hd * r_scale
                z = cp * hh * r_scale
                ring.append(bm.verts.new(hl((x, y, z))))
            grid.append(ring)
        v_top = bm.verts.new(hl((0, 0, hh * r_scale)))
        for iu in range(n_u):
            iun = (iu + 1) % n_u
            bm.faces.new((v_top, grid[0][iu], grid[0][iun]))
        for iv in range(len(grid) - 1):
            for iu in range(n_u):
                iun = (iu + 1) % n_u
                bm.faces.new((grid[iv][iu], grid[iv + 1][iu], grid[iv + 1][iun], grid[iv][iun]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_{suffix}", mesh)
        col.objects.link(obj)
        set_parent_keep(obj, parent)
        assign_material(obj, mat)
        shade_smooth_obj(obj)
        add_subsurf(obj, levels=1, render_levels=2)
        return obj

    def add_draped_hair_sheet(suffix, az_min_deg, az_max_deg, length_z, flare=1.35, wave_amp=0.015, n_u=22, n_v=10):
        """Build a continuous sculpted sweeping sheet of hair around back/sides (NEVER spaghetti sticks!)."""
        H = skel["H"]
        mesh = bpy.data.meshes.new(f"{name}_{suffix}")
        bm = bmesh.new()
        rows = []
        for iv in range(n_v):
            t = iv / max(1, n_v - 1)
            row = []
            for iu in range(n_u):
                a_deg = az_min_deg + (az_max_deg - az_min_deg) * (iu / max(1, n_u - 1))
                a = math.radians(a_deg)
                sx, cy = math.sin(a), math.cos(a)  # 0=front(-Y), 180=back(+Y)
                top_p = hl((sx * hw * 1.08, -cy * hd * 1.08, hh * 0.44))
                # Curve smoothly out over shoulders and down toward target Z
                rad_x = hw * (1.12 + flare * t * 0.55)
                rad_y = hd * (1.12 + flare * t * 0.45)
                wave = wave_amp * t * math.sin(iu * 1.45 + iv * 0.4)
                p = Vector((
                    top_p.x * (1.0 - t) + (sx * rad_x + wave) * t,
                    top_p.y * (1.0 - t) + (skel["head_center"].y - cy * rad_y + 0.06 * H * t) * t,
                    top_p.z * (1.0 - t) + length_z * t,
                ))
                row.append(bm.verts.new(p))
            rows.append(row)
        for iv in range(n_v - 1):
            for iu in range(n_u - 1):
                bm.faces.new((rows[iv][iu], rows[iv][iu + 1], rows[iv + 1][iu + 1], rows[iv + 1][iu]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_{suffix}", mesh)
        col.objects.link(obj)
        set_parent_keep(obj, parent)
        assign_material(obj, hmat)
        shade_smooth_obj(obj)
        add_solidify(obj, thickness=0.016, offset=1.0)
        add_subsurf(obj, levels=1, render_levels=2)
        return obj

    if style == "short_rain":
        add_skull_cap(r_scale=1.10, back_drop=0.20)
        # Soft flattened wet bangs swept across forehead (keeping eyes completely clear!)
        for k, (lx, rx_end, z_end) in enumerate([(-0.55, -0.78, 0.36), (-0.22, -0.35, 0.32), (0.10, 0.25, 0.34), (0.45, 0.68, 0.38)]):
            p0 = hl((lx * hw * 0.7, -hd * 0.65, hh * 0.90))
            p1 = hl((rx_end * hw * 0.95, -hd * 0.98, hh * 0.64))
            p2 = hl((rx_end * hw * 0.98, -hd * 0.96, hh * z_end))
            create_tube(f"{name}_WetBang_{k}", [p0, p1, p2], [(hw * 0.08, hw * 0.20), (hw * 0.06, hw * 0.18), (hw * 0.02, hw * 0.06)], col, parent=parent, mat=hmat, segs=6, subsurf=1)

    elif style == "part_90s":
        add_skull_cap(r_scale=1.12, back_drop=0.24)
        for side in (-1, 1):
            p0 = hl((side * hw * 0.14, -hd * 0.60, hh * 0.96))
            p1 = hl((side * hw * 0.78, -hd * 0.95, hh * 0.70))
            p2 = hl((side * hw * 1.06, -hd * 0.65, hh * 0.26))
            create_tube(f"{name}_Curtain90_{side}", [p0, p1, p2], [(hw * 0.10, hw * 0.26), (hw * 0.10, hw * 0.28), (hw * 0.04, hw * 0.14)], col, parent=parent, mat=hmat, segs=8, subsurf=1)

    elif style == "neat_part":
        add_skull_cap(r_scale=1.08, back_drop=0.18)
        p0 = hl((-hw * 0.50, -hd * 0.55, hh * 0.94))
        p1 = hl((hw * 0.10, -hd * 0.88, hh * 0.84))
        p2 = hl((hw * 0.85, -hd * 0.55, hh * 0.54))
        create_tube(f"{name}_SideSweep", [p0, p1, p2], [(hw * 0.08, hw * 0.22), (hw * 0.10, hw * 0.26), (hw * 0.06, hw * 0.16)], col, parent=parent, mat=hmat, segs=8, subsurf=1)

    elif style == "crew_cut":
        add_skull_cap(r_scale=1.04, back_drop=0.14)

    elif style == "slick_bun":
        add_skull_cap(r_scale=1.06, back_drop=0.20)
        create_sphere_mesh(f"{name}_HairBun", hl((0.0, hd * 1.00, hh * 0.16)), (hw * 0.36, hd * 0.32, hh * 0.32), col, parent=parent, mat=hmat)

    elif style == "small_bun":
        add_skull_cap(r_scale=1.04, back_drop=0.18)
        create_sphere_mesh(f"{name}_SmallBun", hl((0.0, hd * 0.96, hh * 0.05)), (hw * 0.24, hd * 0.22, hh * 0.22), col, parent=parent, mat=hmat)

    elif style == "peasant_bun":
        add_skull_cap(r_scale=1.08, back_drop=0.22)
        # Authentic Northern Vietnam wrapped hair band sitting cleanly on crown ABOVE forehead!
        b_pts = [hl((math.sin(2 * math.pi * i / 16) * hw * 1.06, -math.cos(2 * math.pi * i / 16) * hd * 1.02, hh * (0.68 - 0.10 * math.cos(2 * math.pi * i / 16)))) for i in range(17)]
        create_tube(f"{name}_HairWrap", b_pts, [hw * 0.13] * len(b_pts), col, parent=parent, mat=hmat, segs=8, subsurf=1)
        create_sphere_mesh(f"{name}_LowBun", hl((0.0, hd * 1.00, -hh * 0.06)), (hw * 0.38, hd * 0.30, hh * 0.30), col, parent=parent, mat=hmat)

    elif style == "child_bob":
        add_skull_cap(r_scale=1.10, back_drop=0.20)
        # Cute shoulder-length sculpted bob curtain around sides & back (leaving front face open!)
        add_draped_hair_sheet("BobBack", 75.0, 285.0, skel["neck_base"].z - 0.03 * skel["H"], flare=0.65, wave_amp=0.008)
        # Soft forehead bangs
        p0 = hl((-hw * 0.65, -hd * 0.74, hh * 0.76))
        p1 = hl((0.0, -hd * 1.02, hh * 0.50))
        p2 = hl((hw * 0.65, -hd * 0.74, hh * 0.76))
        create_tube(f"{name}_ChildBangs", [p0, p1, p2], [(hw * 0.08, hw * 0.22), (hw * 0.09, hw * 0.28), (hw * 0.08, hw * 0.22)], col, parent=parent, mat=hmat, segs=8, subsurf=1)
        # Orange fruit hairclip (#E9A75A)
        clip_mat = make_cloth_mat(f"{name}_OrangeClip", "#E9A75A", kind="silk", value_scale=1.0)
        leaf_mat = make_cloth_mat(f"{name}_ClipLeaf", "#4E7A42", kind="cotton", value_scale=1.0)
        create_sphere_mesh(f"{name}_HairClip_Orange", hl((hw * 0.88, -hd * 0.68, hh * 0.56)), (0.015, 0.012, 0.015), col, parent=parent, mat=clip_mat)
        create_sphere_mesh(f"{name}_HairClip_Leaf", hl((hw * 0.86, -hd * 0.70, hh * 0.68)), (0.008, 0.005, 0.005), col, parent=parent, mat=leaf_mat)

    elif style == "tangled_loose":
        # Tín & Quỷ Trùng: Messy unkempt hair sweeping around sides & back — parting cleanly AWAY from the eyes/nose so the face & expression are 100% visible!
        add_skull_cap(r_scale=1.08, back_drop=0.14)
        # Left & right messy hair drapes framing cheeks/ears (never blocking center face, and leaving back-left nape open for Tín's red birthmark!)
        add_draped_hair_sheet("HairSideR", 215.0, 295.0, skel["neck_base"].z - 0.04 * skel["H"], flare=0.75, wave_amp=0.012, n_u=10, n_v=7)
        add_draped_hair_sheet("HairSideL", 65.0, 125.0, skel["neck_base"].z - 0.02 * skel["H"], flare=0.70, wave_amp=0.012, n_u=8, n_v=7)
        # Two wispy forehead side locks
        for side in (-1, 1):
            p0 = hl((side * hw * 0.55, -hd * 0.72, hh * 0.84))
            p1 = hl((side * hw * 0.96, -hd * 0.78, hh * 0.25))
            p2 = hl((side * hw * 1.02, -hd * 0.58, -hh * 0.55))
            create_tube(f"{name}_MessyLock_{side}", [p0, p1, p2], [(hw * 0.06, hw * 0.15), (hw * 0.05, hw * 0.14), (hw * 0.02, hw * 0.05)], col, parent=parent, mat=hmat, segs=6, subsurf=1)

    elif style == "ghost_floor":
        # Thị Lụa: Continuous dramatic sweeping teardrop hair curtain pooling ALL THE WAY TO THE FLOOR (Z=0.02)!
        add_skull_cap(r_scale=1.10, back_drop=0.24)
        add_draped_hair_sheet("FloorHairCape", 65.0, 295.0, 0.02, flare=2.25, wave_amp=0.024, n_u=26, n_v=14)
        # Soft framing locks alongside cheeks leaving pale oval face & eyes clearly visible
        for side in (-1, 1):
            p0 = hl((side * hw * 0.72, -hd * 0.65, hh * 0.74))
            p1 = hl((side * hw * 1.00, -hd * 0.70, -hh * 0.25))
            p2 = Vector((side * skel["sh_hw"] * 0.85, -0.06 * skel["H"], skel["chest_z"] - 0.10 * skel["H"]))
            create_tube(f"{name}_FaceDrape_{side}", [p0, p1, p2], [(hw * 0.07, hw * 0.18), (hw * 0.07, hw * 0.18), (hw * 0.03, hw * 0.08)], col, parent=parent, mat=hmat, segs=6, subsurf=1)

    elif style in ("khan_xep", "khan_dong"):
        t_hex = "#111111" if style == "khan_xep" else "#232128"
        tmat = make_cloth_mat(f"{name}_TurbanMat", t_hex, kind="silk")
        add_skull_cap(r_scale=1.04)
        layers = 5 if style == "khan_xep" else 4
        for lv in range(layers):
            pts = []
            z_off = hh * (0.38 + lv * 0.115)
            r_add = 1.10 + lv * 0.042
            for i in range(25):
                a = 2.0 * math.pi * i / 24
                sx, cy = math.sin(a), math.cos(a)
                v_dip = -abs(sx) * 0.08 * hh if cy > 0 else 0.0
                pts.append(hl((sx * hw * r_add, -cy * hd * r_add, z_off + v_dip)))
            create_tube(f"{name}_TurbanFold_{lv}", pts, [hh * 0.086] * len(pts), col, parent=parent, mat=tmat, segs=8, subsurf=1)


def build_beard(name, skel, hl, style, hex_color, col, parent):
    hh = skel["head_h"] * 0.50
    hw = skel["head_w"] * 0.50
    hd = skel["head_d"] * 0.50
    bmat = make_hair_mat(f"{name}_BeardMat", hex_color)

    if style == "thin_mustache":
        pts = [
            hl((-hw * 0.28, -hd * 0.96, -hh * 0.34)),
            hl((0.0, -hd * 1.10, -hh * 0.30)),
            hl((hw * 0.28, -hd * 0.96, -hh * 0.34)),
        ]
        create_tube(f"{name}_Mustache", pts, [0.0032, 0.0046, 0.0032], col, parent=parent, mat=bmat, segs=6, subsurf=1)

    elif style == "sparse_elder":
        for side in (-1, 1):
            pts = [
                hl((side * hw * 0.08, -hd * 1.03, -hh * 0.32)),
                hl((side * hw * 0.28, -hd * 0.93, -hh * 0.44)),
                hl((side * hw * 0.32, -hd * 0.84, -hh * 0.62)),
            ]
            create_tube(f"{name}_Whisker_{side}", pts, [0.004, 0.0035, 0.0018], col, parent=parent, mat=bmat, segs=6, subsurf=1)
        c_pts = [hl((0.0, -hd * 0.88, -hh * 0.82)), hl((0.0, -hd * 0.92, -hh * 1.18))]
        create_tube(f"{name}_ChinTuft", c_pts, [0.008, 0.003], col, parent=parent, mat=bmat, segs=6, subsurf=1)

    elif style == "rau_ba_chom":
        for side in (-1, 1):
            pts = [
                hl((side * hw * 0.06, -hd * 1.03, -hh * 0.31)),
                hl((side * hw * 0.32, -hd * 0.94, -hh * 0.48)),
                hl((side * hw * 0.38, -hd * 0.84, -hh * 0.98)),
                hl((side * hw * 0.34, -hd * 0.80, -hh * 1.38)),
            ]
            create_tube(f"{name}_BeardSide_{side}", pts, [0.007, 0.011, 0.009, 0.003], col, parent=parent, mat=bmat, segs=8, subsurf=1)
        c_pts = [
            hl((0.0, -hd * 0.88, -hh * 0.78)),
            hl((0.0, -hd * 0.94, -hh * 1.25)),
            hl((0.0, -hd * 0.88, -hh * 1.75)),
        ]
        create_tube(f"{name}_BeardCenter", c_pts, [0.016, 0.014, 0.004], col, parent=parent, mat=bmat, segs=8, subsurf=1)

    elif style == "long_silver":
        for side in (-1, 1):
            pts = [
                hl((side * hw * 0.05, -hd * 1.02, -hh * 0.32)),
                hl((side * hw * 0.28, -hd * 0.93, -hh * 0.55)),
                hl((side * hw * 0.24, -hd * 0.88, -hh * 1.25)),
                hl((side * hw * 0.14, -hd * 0.86, -hh * 1.95)),
            ]
            create_tube(f"{name}_SilverSide_{side}", pts, [0.006, 0.010, 0.009, 0.003], col, parent=parent, mat=bmat, segs=8, subsurf=1)
        c_pts = [
            hl((0.0, -hd * 0.88, -hh * 0.72)),
            hl((0.0, -hd * 0.94, -hh * 1.35)),
            hl((0.0, -hd * 0.90, -hh * 2.10)),
            hl((0.0, -hd * 0.86, -hh * 2.65)),
        ]
        create_tube(f"{name}_SilverBeard", c_pts, [0.022, 0.020, 0.013, 0.004], col, parent=parent, mat=bmat, segs=8, subsurf=1)

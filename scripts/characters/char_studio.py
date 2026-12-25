"""Studio environment, height-gauge wall (0.5m..2.3m), lighting, multi-angle turnaround/silhouette renderer, and GLB exporter."""
import math
import os
import bpy
import bmesh
from mathutils import Vector, Euler
from char_core import (
    get_or_create_collection,
    clear_collection,
    create_box_mesh,
    create_tube,
    make_cloth_mat,
    make_emissive_mat,
    hex_to_rgba,
)

RENDERS_DIR = r"C:\Users\admin\Gameeeeeeee\renders_characters"
EXPORTS_DIR = r"C:\Users\admin\Gameeeeeeee\exports\characters"


def setup_studio(lineup_span=15.0):
    """Build clean dark-neutral horror concept studio with height gauge wall and 3-point lighting."""
    clear_collection("00_Studio")
    col = get_or_create_collection("00_Studio")

    # Studio floor & cyclorama wall
    floor_mat = make_cloth_mat("Studio_FloorMat", "#1D2126", kind="windbreaker")
    wall_mat = make_cloth_mat("Studio_WallMat", "#282E36", kind="cotton")
    line_mat = make_cloth_mat("Studio_GaugeLine", "#6F7B8A", kind="cotton")
    line_2m = make_cloth_mat("Studio_Gauge2m", "#B56A58", kind="cotton")

    create_box_mesh("Studio_Floor", (0.0, 0.0, -0.025), (lineup_span + 10.0, 12.0, 0.05), col, mat=floor_mat)
    create_box_mesh("Studio_BackWall", (0.0, 1.35, 1.65), (lineup_span + 10.0, 0.06, 3.4), col, mat=wall_mat)

    # Height gauge bars at 0.5m, 1.0m, 1.5m, 2.0m, 2.3m
    for h in (0.5, 1.0, 1.5, 2.0, 2.3):
        mat = line_2m if h in (2.0, 2.3) else line_mat
        create_box_mesh(f"Gauge_{h:.1f}m", (0.0, 1.31, h), (lineup_span + 8.0, 0.01, 0.008), col, mat=mat)

    # Studio lights (Key warm-neutral, Fill cool moonlight, Rim crisp back-edge)
    def add_light(name, ltype, loc, rot_deg, energy, color_hex, size=2.5):
        ldata = bpy.data.lights.new(name, type=ltype)
        ldata.energy = energy
        c = hex_to_rgba(color_hex)
        ldata.color = (c[0], c[1], c[2])
        if ltype == "AREA":
            ldata.size = size
            ldata.shape = "RECTANGLE"
            ldata.size_y = size * 0.7
        lobj = bpy.data.objects.new(name, ldata)
        col.objects.link(lobj)
        lobj.location = loc
        lobj.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
        return lobj

    add_light("Key_Light_Center", "AREA", (-2.6, -4.2, 3.4), (58, 0, -28), 320.0, "#FFF2DF", size=3.2)
    add_light("Fill_Light_Cool", "AREA", (3.2, -3.6, 2.4), (66, 0, 36), 140.0, "#BDD4EA", size=3.8)
    add_light("Rim_Light_Back", "AREA", (0.0, 0.95, 3.3), (-132, 0, 0), 220.0, "#DCE8F7", size=4.5)
    # Extra spread lights for full lineup illumination
    add_light("Lineup_Key_Left", "AREA", (-6.2, -4.5, 3.2), (62, 0, -10), 340.0, "#FFF0DC", size=4.0)
    add_light("Lineup_Key_Right", "AREA", (6.2, -4.5, 3.2), (62, 0, 10), 340.0, "#FFF0DC", size=4.0)

    # Main studio camera
    cam_data = bpy.data.cameras.new("Studio_Camera")
    cam_data.lens = 58.0
    cam_obj = bpy.data.objects.new("Studio_Camera", cam_data)
    col.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj
    # Fast, crisp EEVEE sample count so multi-view renders stay brisk
    bpy.context.scene.eevee.taa_render_samples = 24
    return col, cam_obj


def _aim_camera(cam, loc, target, lens=58.0):
    cam.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens


def move_key_lights_to(x_center):
    """Recenter local Key/Fill/Rim lights around a single character at X=x_center for crisp solo renders."""
    offsets = {
        "Key_Light_Center": (x_center - 1.8, -2.8, 2.7),
        "Fill_Light_Cool": (x_center + 2.2, -2.5, 2.0),
        "Rim_Light_Back": (x_center, 0.85, 2.7),
    }
    for lname, pos in offsets.items():
        obj = bpy.data.objects.get(lname)
        if obj:
            obj.location = Vector(pos)


def render_character_sheet(char_root, char_height, out_prefix, show_nape=False):
    """Render Front-3/4 Full Body + Face Close-up (+ optional Back/Nape Birthmark view) and combine into 1 contact sheet PNG using PIL if available, else individual PNGs."""
    os.makedirs(RENDERS_DIR, exist_ok=True)
    scene = bpy.context.scene
    cam = bpy.data.objects.get("Studio_Camera")
    cx = char_root.location.x
    move_key_lights_to(cx)

    mid_z = char_height * 0.50
    head_z = char_height * 0.87
    dist_full = max(2.4, char_height * 1.95)
    dist_head = max(0.82, char_height * 0.54)

    views = [
        ("front", (cx, -dist_full, mid_z + 0.08), (cx, 0.0, mid_z), 55.0),
        ("34", (cx - dist_full * 0.52, -dist_full * 0.86, mid_z + 0.10), (cx, 0.0, mid_z), 55.0),
        ("face", (cx - 0.14, -dist_head, head_z + 0.02), (cx, 0.0, head_z - 0.03), 78.0),
    ]
    if show_nape:
        # Back-left nape close-up specifically verifying red teardrop birthmark!
        views.append(("nape", (cx + 0.36, 0.72, head_z - 0.06), (cx, 0.02, head_z - 0.12), 72.0))
    else:
        views.append(("side", (cx + dist_full * 0.88, -dist_full * 0.28, mid_z + 0.08), (cx, 0.0, mid_z), 55.0))

    scene.render.resolution_x = 640
    scene.render.resolution_y = 800
    saved = []
    for tag, loc, tgt, lens in views:
        _aim_camera(cam, loc, tgt, lens=lens)
        path = os.path.join(RENDERS_DIR, f"{out_prefix}_{tag}.png")
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        saved.append(path)

    # Combine into a crisp 1x4 horizontal turnaround strip if Pillow is installed
    strip_path = os.path.join(RENDERS_DIR, f"{out_prefix}_sheet.png")
    try:
        from PIL import Image
        imgs = [Image.open(p) for p in saved]
        w, h = imgs[0].size
        sheet = Image.new("RGB", (w * len(imgs), h), (22, 25, 30))
        for i, im in enumerate(imgs):
            sheet.paste(im, (i * w, 0))
        sheet.save(strip_path)
        return strip_path
    except Exception:
        return saved[0]


def render_batch_group(roots_and_heights, out_name):
    """Render a group of 4-5 characters side-by-side cleanly in one wide studio shot."""
    os.makedirs(RENDERS_DIR, exist_ok=True)
    scene = bpy.context.scene
    cam = bpy.data.objects.get("Studio_Camera")
    xs = [r.location.x for r, _ in roots_and_heights]
    max_h = max(h for _, h in roots_and_heights)
    cx = (min(xs) + max(xs)) * 0.5
    span = max(xs) - min(xs) + 1.4
    move_key_lights_to(cx)

    dist = max(4.2, span * 1.18)
    _aim_camera(cam, (cx, -dist, max_h * 0.52), (cx, 0.0, max_h * 0.48), lens=50.0)
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    out_path = os.path.join(RENDERS_DIR, f"{out_name}.png")
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    return out_path


def render_lineup_and_silhouette(all_roots_heights):
    """Render:
      1. Full 14-character Height Lineup (color + gauge wall)
      2. Pure-Black Silhouette Verification Render ('Tô đen toàn bộ: vẫn nhận ra từng người')
    """
    os.makedirs(RENDERS_DIR, exist_ok=True)
    scene = bpy.context.scene
    cam = bpy.data.objects.get("Studio_Camera")

    xs = [r.location.x for r, _ in all_roots_heights]
    cx = (min(xs) + max(xs)) * 0.5
    span = max(xs) - min(xs) + 1.6

    # Wide orthographic camera for distortion-free true height comparison (matches Page 1 chart!)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = span
    _aim_camera(cam, (cx, -8.5, 1.20), (cx, 0.0, 1.18), lens=50.0)

    scene.render.resolution_x = 2400
    scene.render.resolution_y = 900
    lineup_path = os.path.join(RENDERS_DIR, "00_Full_Cast_Height_Lineup.png")
    scene.render.filepath = lineup_path
    bpy.ops.render.render(write_still=True)

    # --- Silhouette Check Render (Pure Black Characters on Bright Warm-White Wall) ---
    sil_black = bpy.data.materials.new("_Temp_SilhouetteBlack")
    sil_black.use_nodes = True
    nt = sil_black.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.005, 0.005, 0.006, 1.0)
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])

    sil_bg = make_emissive_mat("_Temp_SilhouetteBG", "#ECE8DF", strength=1.25)

    # Save & override materials temporarily
    saved_mats = {}
    studio_col = bpy.data.collections.get("00_Studio")
    studio_objs = set(studio_col.objects) if studio_col else set()

    for obj in bpy.data.objects:
        if obj.type != "MESH":
            continue
        saved_mats[obj.name] = list(obj.data.materials)
        obj.data.materials.clear()
        if obj in studio_objs:
            if "Gauge_" in obj.name:
                obj.data.materials.append(make_emissive_mat("_Temp_GaugeGrey", "#B8B2A6", strength=1.0))
            else:
                obj.data.materials.append(sil_bg)
        else:
            obj.data.materials.append(sil_black)

    sil_path = os.path.join(RENDERS_DIR, "00_Full_Cast_Silhouette_Check.png")
    scene.render.filepath = sil_path
    bpy.ops.render.render(write_still=True)

    # Restore original materials & perspective camera
    for oname, mats in saved_mats.items():
        obj = bpy.data.objects.get(oname)
        if obj and obj.type == "MESH":
            obj.data.materials.clear()
            for m in mats:
                obj.data.materials.append(m)

    bpy.data.materials.remove(sil_black)
    cam.data.type = "PERSP"
    return lineup_path, sil_path


def export_character_glb(col_name, filename):
    """Export a single character collection cleanly to glTF 2.0 (.glb) centered at origin (0,0,0)."""
    os.makedirs(EXPORTS_DIR, exist_ok=True)
    col = bpy.data.collections.get(col_name)
    if col is None:
        return None
    # Find root empty to temporarily shift to (0,0,0) for game-ready pivot!
    root = None
    for o in col.objects:
        if o.type == "EMPTY" and o.parent is None:
            root = o
            break
    orig_loc = root.location.copy() if root else None
    if root:
        root.location = Vector((0.0, 0.0, 0.0))

    bpy.ops.object.select_all(action="DESELECT")
    for o in col.objects:
        o.select_set(True)

    out_path = os.path.join(EXPORTS_DIR, filename)
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
    )

    if root and orig_loc is not None:
        root.location = orig_loc
    return out_path

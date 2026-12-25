"""Core math, mesh-lofting, PBR material factory, and collection utilities for Ngũ Gian Âm Trạch characters."""
import math
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler


def srgb_to_linear(c):
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def hex_to_rgba(hex_str, alpha=1.0, value_scale=1.0):
    h = hex_str.lstrip("#")
    r = int(h[0:2], 16) / 255.0
    g = int(h[2:4], 16) / 255.0
    b = int(h[4:6], 16) / 255.0
    return (
        srgb_to_linear(min(1.0, max(0.0, r * value_scale))),
        srgb_to_linear(min(1.0, max(0.0, g * value_scale))),
        srgb_to_linear(min(1.0, max(0.0, b * value_scale))),
        alpha,
    )


def get_or_create_collection(name, parent_col=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        if parent_col is None:
            bpy.context.scene.collection.children.link(col)
        else:
            parent_col.children.link(col)
    return col


def clear_collection(name):
    col = bpy.data.collections.get(name)
    if col is None:
        return
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for child in list(col.children):
        clear_collection(child.name)
        bpy.data.collections.remove(child)


def set_parent_keep(child, parent):
    child.parent = parent
    child.matrix_parent_inverse = Matrix.Identity(4)


def assign_material(obj, mat):
    if obj.data is None:
        return
    if len(obj.data.materials) == 0:
        obj.data.materials.append(mat)
    else:
        obj.data.materials[0] = mat


def shade_smooth_obj(obj):
    if obj.type != "MESH":
        return
    mesh = obj.data
    n = len(mesh.polygons)
    if n > 0:
        mesh.polygons.foreach_set("use_smooth", [True] * n)
    mesh.update()


def add_subsurf(obj, levels=1, render_levels=2):
    mod = obj.modifiers.new(name="Subsurf", type="SUBSURF")
    mod.levels = levels
    mod.render_levels = render_levels
    return mod


def add_solidify(obj, thickness=0.004, offset=0.0):
    mod = obj.modifiers.new(name="Solidify", type="SOLIDIFY")
    mod.thickness = thickness
    mod.offset = offset
    return mod


def _set_bsdf(bsdf, name, value):
    inp = bsdf.inputs.get(name)
    if inp is not None:
        inp.default_value = value


def _get_or_new_mat(name):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (520, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (220, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat, nt, bsdf, out


def make_skin_mat(name, hex_color, ghost=False, wet=False, bark=False, mud_height=0.0, dark_crevice=None):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    base_col = hex_to_rgba(hex_color, value_scale=0.92 if not ghost else 0.94)
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    tex_coord.location = (-680, 0)

    if bark:
        # Quỷ Trùng vertical split dead ironwood bark (#4A3526 + earth #2B1D14)
        earth_col = hex_to_rgba(dark_crevice or "#2B1D14", value_scale=0.72)
        bark_col = hex_to_rgba(hex_color, value_scale=0.80)
        mapping = nt.nodes.new("ShaderNodeMapping")
        mapping.location = (-500, 120)
        # Stretch vertically (high X/Y, low Z -> long vertical wood fissures!)
        mapping.inputs["Scale"].default_value = (7.5, 7.5, 0.85)
        nt.links.new(tex_coord.outputs["Object"], mapping.inputs["Vector"])

        vor = nt.nodes.new("ShaderNodeTexVoronoi")
        vor.location = (-300, 220)
        vor.feature = "DISTANCE_TO_EDGE"
        vor.inputs["Scale"].default_value = 9.0
        nt.links.new(mapping.outputs["Vector"], vor.inputs["Vector"])

        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.location = (-300, -40)
        noise.inputs["Scale"].default_value = 18.0
        noise.inputs["Detail"].default_value = 9.0
        noise.inputs["Roughness"].default_value = 0.78
        nt.links.new(mapping.outputs["Vector"], noise.inputs["Vector"])

        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.location = (-80, 220)
        ramp.color_ramp.elements[0].position = 0.03
        ramp.color_ramp.elements[0].color = earth_col
        ramp.color_ramp.elements[1].position = 0.22
        ramp.color_ramp.elements[1].color = bark_col
        nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"])

        mix_c = nt.nodes.new("ShaderNodeMix")
        mix_c.data_type = "RGBA"
        mix_c.location = (60, 180)
        nt.links.new(ramp.outputs["Color"], mix_c.inputs[6])
        mix_c.inputs[7].default_value = earth_col
        nt.links.new(noise.outputs["Fac"], mix_c.inputs["Factor"])
        nt.links.new(mix_c.outputs[2], bsdf.inputs["Base Color"])

        math_b = nt.nodes.new("ShaderNodeMath")
        math_b.operation = "MULTIPLY"
        math_b.location = (-80, -60)
        nt.links.new(vor.outputs["Distance"], math_b.inputs[0])
        nt.links.new(noise.outputs["Fac"], math_b.inputs[1])

        bump = nt.nodes.new("ShaderNodeBump")
        bump.location = (60, -140)
        bump.inputs["Strength"].default_value = 0.65
        bump.inputs["Distance"].default_value = 0.008
        nt.links.new(math_b.outputs["Value"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

        _set_bsdf(bsdf, "Roughness", 0.90)
        _set_bsdf(bsdf, "Specular IOR Level", 0.18)
        _set_bsdf(bsdf, "Subsurface Weight", 0.0)
        return mat

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.location = (-400, 80)
    noise.inputs["Scale"].default_value = 38.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.62
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

    shade_col = hex_to_rgba(hex_color, value_scale=0.80)
    mix_s = nt.nodes.new("ShaderNodeMix")
    mix_s.data_type = "RGBA"
    mix_s.location = (-120, 140)
    mix_s.inputs[6].default_value = shade_col
    mix_s.inputs[7].default_value = base_col
    nt.links.new(noise.outputs["Fac"], mix_s.inputs["Factor"])
    nt.links.new(mix_s.outputs[2], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.location = (20, -120)
    bump.inputs["Strength"].default_value = 0.06 if not ghost else 0.12
    bump.inputs["Distance"].default_value = 0.0018
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    if ghost:
        _set_bsdf(bsdf, "Roughness", 0.42 if wet else 0.68)
        _set_bsdf(bsdf, "Subsurface Weight", 0.05)
        _set_bsdf(bsdf, "Coat Weight", 0.22 if wet else 0.0)
        _set_bsdf(bsdf, "Coat Roughness", 0.25)
        _set_bsdf(bsdf, "Specular IOR Level", 0.35)
    else:
        _set_bsdf(bsdf, "Roughness", 0.48 if wet else 0.62)
        _set_bsdf(bsdf, "Subsurface Weight", 0.18)
        _set_bsdf(bsdf, "Subsurface Scale", 0.012)
        _set_bsdf(bsdf, "Specular IOR Level", 0.42)
        if wet:
            _set_bsdf(bsdf, "Coat Weight", 0.08)
            _set_bsdf(bsdf, "Coat Roughness", 0.36)
    return mat


def make_cloth_mat(name, hex_color, kind="cotton", plaid_hex=None, worn=False, dirt_hex=None, dirt_amt=0.0, value_scale=0.88):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    base_col = hex_to_rgba(hex_color, value_scale=value_scale)
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    tex_coord.location = (-740, 0)

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.location = (-480, 120)
    noise.inputs["Scale"].default_value = 85.0 if kind in ("silk", "lua", "linh") else 55.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.65
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

    macro = nt.nodes.new("ShaderNodeTexNoise")
    macro.location = (-480, -80)
    macro.inputs["Scale"].default_value = 7.0
    macro.inputs["Detail"].default_value = 5.0
    nt.links.new(tex_coord.outputs["Object"], macro.inputs["Vector"])

    if plaid_hex is not None:
        wx = nt.nodes.new("ShaderNodeTexWave")
        wx.location = (-320, 380)
        wx.wave_type = "BANDS"
        wx.bands_direction = "X"
        wx.inputs["Scale"].default_value = 18.0
        nt.links.new(tex_coord.outputs["Object"], wx.inputs["Vector"])

        wz = nt.nodes.new("ShaderNodeTexWave")
        wz.location = (-320, 200)
        wz.wave_type = "BANDS"
        wz.bands_direction = "Z"
        wz.inputs["Scale"].default_value = 18.0
        nt.links.new(tex_coord.outputs["Object"], wz.inputs["Vector"])

        padd = nt.nodes.new("ShaderNodeMath")
        padd.operation = "MAXIMUM"
        padd.location = (-120, 300)
        nt.links.new(wx.outputs["Fac"], padd.inputs[0])
        nt.links.new(wz.outputs["Fac"], padd.inputs[1])

        pramp = nt.nodes.new("ShaderNodeValToRGB")
        pramp.location = (-120, 120)
        pramp.color_ramp.elements[0].position = 0.72
        pramp.color_ramp.elements[0].color = base_col
        pramp.color_ramp.elements[1].position = 0.88
        pramp.color_ramp.elements[1].color = hex_to_rgba(plaid_hex, value_scale=value_scale)
        nt.links.new(padd.outputs["Value"], pramp.inputs["Fac"])
        color_socket = pramp.outputs["Color"]
    else:
        dark_col = hex_to_rgba(hex_color, value_scale=value_scale * (0.68 if worn else 0.86))
        mix_w = nt.nodes.new("ShaderNodeMix")
        mix_w.data_type = "RGBA"
        mix_w.location = (-180, 120)
        mix_w.inputs[6].default_value = dark_col
        mix_w.inputs[7].default_value = base_col
        nt.links.new(macro.outputs["Fac"], mix_w.inputs["Factor"])
        color_socket = mix_w.outputs[2]

    if dirt_hex and dirt_amt > 0.0:
        dramp = nt.nodes.new("ShaderNodeMapRange")
        dramp.location = (-220, -140)
        dramp.inputs["From Min"].default_value = 0.35
        dramp.inputs["From Max"].default_value = 0.72
        dramp.inputs["To Min"].default_value = 0.0
        dramp.inputs["To Max"].default_value = dirt_amt
        dramp.clamp = True
        nt.links.new(macro.outputs["Fac"], dramp.inputs["Value"])

        mix_d = nt.nodes.new("ShaderNodeMix")
        mix_d.data_type = "RGBA"
        mix_d.location = (20, 120)
        mix_d.inputs[7].default_value = hex_to_rgba(dirt_hex, value_scale=0.75)
        nt.links.new(dramp.outputs["Result"], mix_d.inputs["Factor"])
        nt.links.new(color_socket, mix_d.inputs[6])
        color_socket = mix_d.outputs[2]

    nt.links.new(color_socket, bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.location = (20, -140)
    bump.inputs["Strength"].default_value = 0.22 if kind == "knit" else (0.06 if kind in ("silk", "lua", "linh") else 0.14)
    bump.inputs["Distance"].default_value = 0.0025
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    if kind in ("silk", "lua", "linh", "gam"):
        _set_bsdf(bsdf, "Roughness", 0.42 if kind == "linh" else 0.56)
        _set_bsdf(bsdf, "Sheen Weight", 0.45)
        _set_bsdf(bsdf, "Sheen Roughness", 0.40)
        _set_bsdf(bsdf, "Specular IOR Level", 0.35)
    elif kind == "knit":
        _set_bsdf(bsdf, "Roughness", 0.92)
        _set_bsdf(bsdf, "Sheen Weight", 0.65)
        _set_bsdf(bsdf, "Specular IOR Level", 0.18)
    elif kind == "windbreaker":
        _set_bsdf(bsdf, "Roughness", 0.68)
        _set_bsdf(bsdf, "Specular IOR Level", 0.35)
        _set_bsdf(bsdf, "Sheen Weight", 0.12)
    else:
        _set_bsdf(bsdf, "Roughness", 0.88)
        _set_bsdf(bsdf, "Sheen Weight", 0.18)
        _set_bsdf(bsdf, "Specular IOR Level", 0.20)
    return mat


def make_hair_mat(name, hex_color, glossy=False, wet=False, salt_pepper=False):
    """Natural low-glare dark/grey hair (never metallic grey spikes!)."""
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    base_col = hex_to_rgba(hex_color, value_scale=0.80)
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    tex_coord.location = (-540, 0)

    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.location = (-360, 0)
    mapping.inputs["Scale"].default_value = (14.0, 14.0, 2.0)
    nt.links.new(tex_coord.outputs["Object"], mapping.inputs["Vector"])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.location = (-160, 60)
    noise.inputs["Scale"].default_value = 18.0
    noise.inputs["Detail"].default_value = 6.0
    nt.links.new(mapping.outputs["Vector"], noise.inputs["Vector"])

    if salt_pepper:
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.location = (20, 120)
        ramp.color_ramp.elements[0].position = 0.44
        ramp.color_ramp.elements[0].color = hex_to_rgba("#161618")
        ramp.color_ramp.elements[1].position = 0.66
        ramp.color_ramp.elements[1].color = hex_to_rgba("#9B9CA2")
        nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    else:
        _set_bsdf(bsdf, "Base Color", base_col)

    bump = nt.nodes.new("ShaderNodeBump")
    bump.location = (20, -100)
    bump.inputs["Strength"].default_value = 0.20
    bump.inputs["Distance"].default_value = 0.002
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    _set_bsdf(bsdf, "Roughness", 0.36 if glossy else (0.45 if wet else 0.72))
    _set_bsdf(bsdf, "Specular IOR Level", 0.32 if (glossy or wet) else 0.16)
    _set_bsdf(bsdf, "Coat Weight", 0.22 if glossy else (0.14 if wet else 0.0))
    _set_bsdf(bsdf, "Coat Roughness", 0.28)
    return mat


def make_metal_mat(name, hex_color, roughness=0.38, metallic=0.88):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    _set_bsdf(bsdf, "Base Color", hex_to_rgba(hex_color))
    _set_bsdf(bsdf, "Metallic", metallic)
    _set_bsdf(bsdf, "Roughness", roughness)
    return mat


def make_wood_mat(name, hex_color, roughness=0.72, glossy=False):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    tex_coord.location = (-560, 0)
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.location = (-380, 0)
    mapping.inputs["Scale"].default_value = (6.0, 6.0, 1.0)
    nt.links.new(tex_coord.outputs["Object"], mapping.inputs["Vector"])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.location = (-180, 80)
    noise.inputs["Scale"].default_value = 14.0
    noise.inputs["Detail"].default_value = 7.0
    nt.links.new(mapping.outputs["Vector"], noise.inputs["Vector"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.location = (20, 120)
    mix.inputs[6].default_value = hex_to_rgba(hex_color, value_scale=0.62)
    mix.inputs[7].default_value = hex_to_rgba(hex_color, value_scale=0.88)
    nt.links.new(noise.outputs["Fac"], mix.inputs["Factor"])
    nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.location = (20, -100)
    bump.inputs["Strength"].default_value = 0.25
    bump.inputs["Distance"].default_value = 0.003
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    _set_bsdf(bsdf, "Roughness", 0.30 if glossy else roughness)
    _set_bsdf(bsdf, "Coat Weight", 0.35 if glossy else 0.0)
    return mat


def make_jade_mat(name, hex_color="#5F9E7D"):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    _set_bsdf(bsdf, "Base Color", hex_to_rgba(hex_color))
    _set_bsdf(bsdf, "Roughness", 0.14)
    _set_bsdf(bsdf, "Subsurface Weight", 0.45)
    _set_bsdf(bsdf, "Subsurface Scale", 0.01)
    _set_bsdf(bsdf, "Coat Weight", 0.85)
    _set_bsdf(bsdf, "Coat Roughness", 0.06)
    return mat


def make_emissive_mat(name, hex_color, strength=3.5, roughness=0.25):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    col = hex_to_rgba(hex_color)
    _set_bsdf(bsdf, "Base Color", col)
    _set_bsdf(bsdf, "Roughness", roughness)
    _set_bsdf(bsdf, "Emission Color", col)
    _set_bsdf(bsdf, "Emission Strength", strength)
    return mat


def make_eye_mat(name, eye_r=0.012, iris_hex="#26170E", sclera_hex="#EBE4DA", bloodshot=False, cloudy=False, red_glow=False):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    if red_glow:
        col = hex_to_rgba("#C4141B")
        _set_bsdf(bsdf, "Base Color", col)
        _set_bsdf(bsdf, "Emission Color", col)
        _set_bsdf(bsdf, "Emission Strength", 5.5)
        _set_bsdf(bsdf, "Roughness", 0.10)
        return mat

    tc = nt.nodes.new("ShaderNodeTexCoord")
    tc.location = (-780, 0)
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    sep.location = (-600, 0)
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])

    mx = nt.nodes.new("ShaderNodeMath")
    mx.operation = "MULTIPLY"
    mx.location = (-420, 120)
    nt.links.new(sep.outputs["X"], mx.inputs[0])
    nt.links.new(sep.outputs["X"], mx.inputs[1])

    mz = nt.nodes.new("ShaderNodeMath")
    mz.operation = "MULTIPLY"
    mz.location = (-420, -40)
    nt.links.new(sep.outputs["Z"], mz.inputs[0])
    nt.links.new(sep.outputs["Z"], mz.inputs[1])

    add = nt.nodes.new("ShaderNodeMath")
    add.operation = "ADD"
    add.location = (-240, 60)
    nt.links.new(mx.outputs["Value"], add.inputs[0])
    nt.links.new(mz.outputs["Value"], add.inputs[1])

    sq = nt.nodes.new("ShaderNodeMath")
    sq.operation = "SQRT"
    sq.location = (-80, 60)
    nt.links.new(add.outputs["Value"], sq.inputs[0])

    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.location = (60, 60)
    mr.inputs["From Min"].default_value = 0.0
    mr.inputs["From Max"].default_value = max(0.005, eye_r)
    mr.clamp = True
    nt.links.new(sq.outputs["Value"], mr.inputs["Value"])

    sclera = hex_to_rgba("#DCA8A4" if bloodshot else sclera_hex)
    iris = hex_to_rgba("#8E969C" if cloudy else iris_hex)
    pupil = hex_to_rgba("#4E555B" if cloudy else "#050404")

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.location = (-100, 320)
    cr = ramp.color_ramp
    cr.elements[0].position = 0.24
    cr.elements[0].color = pupil
    e1 = cr.elements.new(0.28)
    e1.color = iris
    e2 = cr.elements.new(0.52)
    e2.color = hex_to_rgba("#120C08" if not cloudy else "#656D74")
    cr.elements[1].position = 0.58
    cr.elements[1].color = sclera
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    _set_bsdf(bsdf, "Roughness", 0.06 if not cloudy else 0.34)
    _set_bsdf(bsdf, "Coat Weight", 1.0 if not cloudy else 0.25)
    _set_bsdf(bsdf, "Coat Roughness", 0.03)
    return mat


def make_birthmark_mat(name="Mat_BotDo_Red"):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    _set_bsdf(bsdf, "Base Color", hex_to_rgba("#A81922"))
    _set_bsdf(bsdf, "Roughness", 0.48)
    _set_bsdf(bsdf, "Subsurface Weight", 0.14)
    return mat


def make_wax_mat(name="Mat_RedWax"):
    mat, nt, bsdf, _ = _get_or_new_mat(name)
    _set_bsdf(bsdf, "Base Color", hex_to_rgba("#A21A22"))
    _set_bsdf(bsdf, "Roughness", 0.26)
    _set_bsdf(bsdf, "Subsurface Weight", 0.35)
    _set_bsdf(bsdf, "Coat Weight", 0.45)
    return mat


# ---------------------------------------------------------------------------
# GEOMETRY / LOFTING PRIMITIVES
# ---------------------------------------------------------------------------

def create_mesh_from_rings(name, rings, col, parent=None, mat=None, cap_start=True, cap_end=True, subsurf=1):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()

    n_rings = len(rings)
    n_seg = len(rings[0])
    bm_rings = [[bm.verts.new(v) for v in ring] for ring in rings]

    for i in range(n_rings - 1):
        r0 = bm_rings[i]
        r1 = bm_rings[i + 1]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            try:
                bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))
            except ValueError:
                pass

    if cap_start and n_seg >= 3:
        center = sum(rings[0], Vector()) / n_seg
        vc = bm.verts.new(center)
        r0 = bm_rings[0]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            try:
                bm.faces.new((vc, r0[jn], r0[j]))
            except ValueError:
                pass

    if cap_end and n_seg >= 3:
        center = sum(rings[-1], Vector()) / n_seg
        vc = bm.verts.new(center)
        rl = bm_rings[-1]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            try:
                bm.faces.new((vc, rl[j], rl[jn]))
            except ValueError:
                pass

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    if parent is not None:
        set_parent_keep(obj, parent)
    if mat is not None:
        assign_material(obj, mat)
    shade_smooth_obj(obj)
    if subsurf > 0:
        add_subsurf(obj, levels=subsurf, render_levels=max(subsurf, 2))
    return obj


def _compute_pt_frames(pts):
    n = len(pts)
    tangents = []
    for i in range(n):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        if t.length < 1e-7:
            t = Vector((0, 0, 1))
        else:
            t.normalize()
        tangents.append(t)

    ref = Vector((0, -1, 0)) if abs(tangents[0].y) < 0.9 else Vector((1, 0, 0))
    n0 = ref - tangents[0] * ref.dot(tangents[0])
    n0.normalize()
    b0 = tangents[0].cross(n0).normalized()

    frames = [(tangents[0], n0, b0)]
    for i in range(1, n):
        t_prev, n_prev, _ = frames[-1]
        t_cur = tangents[i]
        axis = t_prev.cross(t_cur)
        if axis.length > 1e-6:
            axis.normalize()
            angle = math.acos(max(-1.0, min(1.0, t_prev.dot(t_cur))))
            rot = Matrix.Rotation(angle, 3, axis)
            n_cur = (rot @ n_prev).normalized()
        else:
            n_cur = n_prev.copy()
        b_cur = t_cur.cross(n_cur).normalized()
        frames.append((t_cur, n_cur, b_cur))
    return frames


def create_tube(name, pts, radii, col, parent=None, mat=None, segs=12,
                eccentricity=1.0, cap_start=True, cap_end=True, subsurf=1,
                fold_amp=0.0, fold_freq=7):
    vpts = [Vector(p) for p in pts]
    frames = _compute_pt_frames(vpts)
    rings = []
    for i, p in enumerate(vpts):
        _, n, b = frames[i]
        r = radii[i]
        if isinstance(r, (tuple, list)):
            rn, rb = r[0], r[1]
        else:
            rn, rb = r, r * eccentricity
        t = i / max(1, len(vpts) - 1)
        ring = []
        for j in range(segs):
            ang = 2.0 * math.pi * j / segs
            f_mod = 1.0
            if fold_amp > 0.0:
                f_mod += fold_amp * t * math.sin(ang * fold_freq + i * 0.35)
            v = p + n * (math.cos(ang) * rn * f_mod) + b * (math.sin(ang) * rb * f_mod)
            ring.append(v)
        rings.append(ring)
    return create_mesh_from_rings(
        name, rings, col, parent=parent, mat=mat,
        cap_start=cap_start, cap_end=cap_end, subsurf=subsurf
    )


def resample_polyline(pts, n_samples):
    """Safe, clamped Catmull-Rom spline resampling (zero floating-point overshoot!)."""
    vpts = [Vector(p) for p in pts]
    if len(vpts) < 2:
        return [vpts[0].copy() for _ in range(n_samples)]
    dists = [0.0]
    for i in range(1, len(vpts)):
        dists.append(dists[-1] + (vpts[i] - vpts[i - 1]).length)
    total = dists[-1]
    if total < 1e-7:
        return [vpts[0].copy() for _ in range(n_samples)]

    def sample_at(s):
        s = min(total, max(0.0, s))
        idx = len(dists) - 2
        for k in range(len(dists) - 1):
            if s <= dists[k + 1]:
                idx = k
                break
        seg_len = max(1e-7, dists[idx + 1] - dists[idx])
        u = min(1.0, max(0.0, (s - dists[idx]) / seg_len))
        p0 = vpts[max(0, idx - 1)]
        p1 = vpts[idx]
        p2 = vpts[min(len(vpts) - 1, idx + 1)]
        p3 = vpts[min(len(vpts) - 1, idx + 2)]
        u2 = u * u
        u3 = u2 * u
        return 0.5 * (
            (2.0 * p1)
            + (-p0 + p2) * u
            + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * u2
            + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * u3
        )

    return [sample_at(total * i / max(1, n_samples - 1)) for i in range(n_samples)]


def create_iron_chain(name, pts, col, parent=None, mat=None, link_len=0.046, link_w=0.025, wire_r=0.005):
    vpts = [Vector(p) for p in pts]
    total_len = sum((vpts[i + 1] - vpts[i]).length for i in range(len(vpts) - 1))
    step = link_len * 0.68
    n_links = max(3, int(total_len / step))
    sampled = resample_polyline(vpts, n_links + 1)
    frames = _compute_pt_frames(sampled)

    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()

    ring_segs = 10
    tube_segs = 6
    a = link_len * 0.5
    b = link_w * 0.5

    for idx in range(n_links):
        center = (sampled[idx] + sampled[idx + 1]) * 0.5
        t, n, bn = frames[idx]
        if idx % 2 == 1:
            n, bn = bn, -n

        loop_verts = []
        for i in range(ring_segs):
            th = 2.0 * math.pi * i / ring_segs
            ct, st = math.cos(th), math.sin(th)
            pos = center + t * (a * ct) + n * (b * st)
            tang = (-t * (a * st) + n * (b * ct)).normalized()
            rad_out = (t * (b * ct) + n * (a * st)).normalized()
            rad_side = tang.cross(rad_out).normalized()
            ring = []
            for j in range(tube_segs):
                ph = 2.0 * math.pi * j / tube_segs
                v = pos + (rad_out * math.cos(ph) + rad_side * math.sin(ph)) * wire_r
                ring.append(bm.verts.new(v))
            loop_verts.append(ring)

        for i in range(ring_segs):
            inext = (i + 1) % ring_segs
            for j in range(tube_segs):
                jnext = (j + 1) % tube_segs
                bm.faces.new((
                    loop_verts[i][j],
                    loop_verts[inext][j],
                    loop_verts[inext][jnext],
                    loop_verts[i][jnext],
                ))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    if parent is not None:
        set_parent_keep(obj, parent)
    if mat is not None:
        assign_material(obj, mat)
    shade_smooth_obj(obj)
    return obj


def create_sphere_mesh(name, center, radius_xyz, col, parent=None, mat=None, segs=18, rings=12, rot_euler=None):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    rx, ry, rz = radius_xyz if isinstance(radius_xyz, (tuple, list)) else (radius_xyz, radius_xyz, radius_xyz)
    rot_m = Euler(rot_euler, 'XYZ').to_matrix() if rot_euler else Matrix.Identity(3)
    c = Vector(center)
    for v in bm.verts:
        p = Vector((v.co.x * rx, v.co.y * ry, v.co.z * rz))
        v.co = c + (rot_m @ p)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    if parent is not None:
        set_parent_keep(obj, parent)
    if mat is not None:
        assign_material(obj, mat)
    shade_smooth_obj(obj)
    return obj


def create_box_mesh(name, center, size_xyz, col, parent=None, mat=None, rot_euler=None, bevel=0.0):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    sx, sy, sz = size_xyz
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
    if bevel > 0.0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES')
    rot_m = Euler(rot_euler, 'XYZ').to_matrix() if rot_euler else Matrix.Identity(3)
    c = Vector(center)
    for v in bm.verts:
        v.co = c + (rot_m @ v.co)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    if parent is not None:
        set_parent_keep(obj, parent)
    if mat is not None:
        assign_material(obj, mat)
    shade_smooth_obj(obj)
    return obj


def create_cylinder_mesh(name, p0, p1, r0, r1, col, parent=None, mat=None, segs=16, cap=True):
    return create_tube(
        name, [p0, p1], [r0, r1], col, parent=parent, mat=mat,
        segs=segs, cap_start=cap, cap_end=cap, subsurf=0
    )

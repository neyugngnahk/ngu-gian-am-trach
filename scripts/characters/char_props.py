"""Signature props and storytelling accessories for all 14 Ngũ Gian Âm Trạch character models."""
import math
import bpy
from mathutils import Vector, Euler
from char_core import (
    create_tube,
    create_sphere_mesh,
    create_box_mesh,
    create_cylinder_mesh,
    create_iron_chain,
    make_metal_mat,
    make_wood_mat,
    make_cloth_mat,
    make_emissive_mat,
    make_jade_mat,
    make_skin_mat,
)


def prop_storm_lantern(name, hand_pos, col, parent):
    """Đặng Nhật Minh: Classic kerosene storm lantern (đèn bão) held in LEFT hand (+X)."""
    iron = make_metal_mat(f"{name}_LanternIron", "#3D4245", roughness=0.52, metallic=0.85)
    brass = make_metal_mat(f"{name}_LanternBrass", "#9A7A3A", roughness=0.38, metallic=0.88)
    glow = make_emissive_mat(f"{name}_LanternGlow", "#FFBB58", strength=6.5)

    # Bail handle at hand_pos, body hanging vertically down (-Z)
    top = hand_pos + Vector((0.0, -0.04, -0.02))
    # Wire bail handle
    bail = [
        top + Vector((-0.055, 0, -0.06)),
        top + Vector((-0.045, 0, -0.01)),
        top + Vector((0.0, 0, 0.015)),
        top + Vector((0.045, 0, -0.01)),
        top + Vector((0.055, 0, -0.06)),
    ]
    create_tube(f"{name}_LanternBail", bail, [0.003] * len(bail), col, parent=parent, mat=iron, segs=6, subsurf=1)

    # Cap chimney
    create_cylinder_mesh(f"{name}_LanternCap", top + Vector((0, 0, -0.045)), top + Vector((0, 0, -0.095)), 0.022, 0.058, col, parent=parent, mat=iron)
    # Glowing bulbous glass globe
    globe_c = top + Vector((0, 0, -0.155))
    create_sphere_mesh(f"{name}_LanternGlobe", globe_c, (0.052, 0.052, 0.062), col, parent=parent, mat=glow, segs=16, rings=12)
    # Two side air-tubes (classic hurricane lantern silhouette!)
    for side in (-1, 1):
        t_pts = [
            top + Vector((side * 0.036, 0, -0.065)),
            top + Vector((side * 0.072, 0, -0.105)),
            top + Vector((side * 0.074, 0, -0.185)),
            top + Vector((side * 0.056, 0, -0.225)),
        ]
        create_tube(f"{name}_LanternTube_{side}", t_pts, [0.0065] * len(t_pts), col, parent=parent, mat=iron, segs=8, subsurf=1)
    # Fuel base tank
    create_cylinder_mesh(f"{name}_LanternBase", top + Vector((0, 0, -0.215)), top + Vector((0, 0, -0.268)), 0.058, 0.072, col, parent=parent, mat=iron)
    create_cylinder_mesh(f"{name}_LanternCollar", top + Vector((0, 0, -0.205)), top + Vector((0, 0, -0.222)), 0.042, 0.052, col, parent=parent, mat=brass)


def prop_brocade_bag(name, skel, col, parent):
    """Đặng Nhật Minh: Crossbody hand-stitched maroon cloth bag (#7A2A2A) slung off-center on right hip (-X)."""
    H = skel["H"]
    bag_mat = make_cloth_mat(f"{name}_BagMaroon", "#7A2A2A", kind="cotton", worn=True)
    trim_mat = make_cloth_mat(f"{name}_BagEmbroidery", "#E9A75A", kind="cotton")  # Subtle motif echoing Thảo's scarf!

    # Strap from left shoulder (+X) diagonally across chest to right hip (-X)
    lsh = skel["l_sh"]
    rhip = skel["r_hip"] + Vector((-0.055 * H, 0.01 * H, -0.04 * H))
    strap_front = [
        lsh + Vector((-0.02 * H, 0.01 * H, 0.03 * H)),
        Vector((0.02 * H, skel["chest"].y - 0.095 * H, skel["chest"].z - 0.04 * H)),
        Vector((-0.06 * H, skel["waist"].y - 0.088 * H, skel["waist"].z - 0.03 * H)),
        rhip + Vector((0.0, -0.03, 0.06)),
    ]
    strap_back = [
        lsh + Vector((-0.02 * H, 0.01 * H, 0.03 * H)),
        Vector((0.01 * H, skel["chest"].y + 0.098 * H, skel["chest"].z - 0.05 * H)),
        Vector((-0.07 * H, skel["waist"].y + 0.092 * H, skel["waist"].z - 0.04 * H)),
        rhip + Vector((0.0, 0.03, 0.06)),
    ]
    create_tube(f"{name}_BagStrapF", strap_front, [(0.004, 0.016)] * len(strap_front), col, parent=parent, mat=bag_mat, segs=6, subsurf=1)
    create_tube(f"{name}_BagStrapB", strap_back, [(0.004, 0.016)] * len(strap_back), col, parent=parent, mat=bag_mat, segs=6, subsurf=1)

    # Slouched rectangular brocade bag body
    bag_c = rhip + Vector((-0.03, 0.0, -0.05))
    create_box_mesh(f"{name}_BagBody", bag_c, (0.078, 0.21, 0.23), col, parent=parent, mat=bag_mat, rot_euler=(0.0, 0.14, 0.08), bevel=0.016)
    # Embroidered flap stripe (matching Thảo's scarf pattern!)
    create_box_mesh(f"{name}_BagFlapTrim", bag_c + Vector((-0.042, 0.0, 0.025)), (0.008, 0.18, 0.018), col, parent=parent, mat=trim_mat, rot_euler=(0.0, 0.14, 0.08))


def prop_paper_lantern(name, hand_pos, col, parent):
    """Lão Quản Gia: Glowing pleated amber-yellow paper lantern (#D99A35) suspended on a short pole at face height."""
    wood = make_wood_mat(f"{name}_StickWood", "#543B24")
    paper = make_emissive_mat(f"{name}_PaperGlow", "#D99A35", strength=4.2, roughness=0.55)
    rim = make_wood_mat(f"{name}_LanternRim", "#2D1E14")

    # Bamboo handle stick extending forward (-Y) from hand
    p0 = hand_pos + Vector((0.0, 0.06, -0.02))
    p1 = hand_pos + Vector((0.0, -0.26, 0.07))
    create_tube(f"{name}_LanternPole", [p0, p1], [0.008, 0.006], col, parent=parent, mat=wood, segs=8, subsurf=0)
    # Hanging string
    s0 = p1
    s1 = p1 + Vector((0.0, 0.0, -0.08))
    create_tube(f"{name}_LanternString", [s0, s1], [0.002, 0.002], col, parent=parent, mat=rim, segs=6, subsurf=0)
    # Accordion pleated cylindrical paper lantern
    c = s1 + Vector((0.0, 0.0, -0.105))
    create_cylinder_mesh(f"{name}_LanternCapTop", s1, s1 + Vector((0, 0, -0.018)), 0.052, 0.060, col, parent=parent, mat=rim)
    create_sphere_mesh(f"{name}_LanternPaper", c, (0.086, 0.086, 0.108), col, parent=parent, mat=paper, segs=18, rings=12)
    # Horizontal bamboo ribs on lantern
    for dz in (-0.06, -0.02, 0.02, 0.06):
        pts = []
        r = 0.088 * math.sqrt(max(0.2, 1.0 - (dz / 0.115) ** 2))
        for i in range(19):
            a = 2.0 * math.pi * i / 18
            pts.append(c + Vector((math.cos(a) * r, math.sin(a) * r, dz)))
        create_tube(f"{name}_LanternRib_{dz:.2f}", pts, [0.0025] * len(pts), col, parent=parent, mat=rim, segs=4, subsurf=0)
    create_cylinder_mesh(f"{name}_LanternCapBot", c + Vector((0, 0, -0.10)), c + Vector((0, 0, -0.118)), 0.056, 0.048, col, parent=parent, mat=rim)


def prop_brass_keyring(name, hand_pos, col, parent):
    """Đặng Văn Khải: Heavy ring of antique brass keys (#A07A2C)."""
    brass = make_metal_mat(f"{name}_BrassKeys", "#A07A2C", roughness=0.34, metallic=0.92)
    ring_c = hand_pos + Vector((0.0, -0.055, -0.035))
    r_pts = []
    for i in range(17):
        a = 2.0 * math.pi * i / 16
        r_pts.append(ring_c + Vector((math.cos(a) * 0.024, 0.0, math.sin(a) * 0.024)))
    create_tube(f"{name}_KeyRing", r_pts, [0.0032] * len(r_pts), col, parent=parent, mat=brass, segs=6, subsurf=1)

    for k, ang in enumerate((-0.42, -0.20, 0.02, 0.24, 0.45)):
        klen = 0.085 + (k % 2) * 0.016
        base = ring_c + Vector((math.sin(ang) * 0.014, -0.004 * (k - 2), -0.022))
        tip = base + Vector((math.sin(ang) * klen, -0.010, -math.cos(ang) * klen))
        create_tube(f"{name}_KeyStem_{k}", [base, tip], [0.0035, 0.0032], col, parent=parent, mat=brass, segs=6, subsurf=0)
        # Key bit teeth
        create_box_mesh(f"{name}_KeyTeeth_{k}", tip + Vector((0.008, 0, 0.012)), (0.018, 0.004, 0.016), col, parent=parent, mat=brass)


def prop_tin_box_and_hammer(name, skel, col, parent):
    """Đặng Văn Thọ (Ông Nội): Vintage iron biscuit tin (#8A8F94) holding cassette tapes + hammer tucked at waist."""
    tin = make_metal_mat(f"{name}_TinBox", "#8A8F94", roughness=0.45, metallic=0.82)
    wood = make_wood_mat(f"{name}_HammerWood", "#6E4C30")
    iron = make_metal_mat(f"{name}_HammerIron", "#3B3E42", roughness=0.58, metallic=0.86)

    # Tin box hugged between both hands against chest
    mid_h = (skel["l_wrist"] + skel["r_wrist"]) * 0.5 + Vector((0.0, -0.05, 0.0))
    create_box_mesh(f"{name}_TinBoxBody", mid_h, (0.24, 0.14, 0.18), col, parent=parent, mat=tin, rot_euler=(0.12, 0.0, 0.0), bevel=0.008)
    create_box_mesh(f"{name}_TinBoxLid", mid_h + Vector((0, -0.004, 0.092)), (0.252, 0.152, 0.022), col, parent=parent, mat=tin, rot_euler=(0.12, 0.0, 0.0), bevel=0.005)

    # Small claw hammer tucked into waist sash on right hip
    hp = skel["r_hip"] + Vector((-0.075, -0.03, 0.08))
    create_cylinder_mesh(f"{name}_HammerHandle", hp + Vector((0, 0, 0.07)), hp + Vector((-0.03, 0.02, -0.22)), 0.012, 0.015, col, parent=parent, mat=wood)
    create_box_mesh(f"{name}_HammerHead", hp + Vector((0.0, -0.01, 0.08)), (0.026, 0.092, 0.026), col, parent=parent, mat=iron, bevel=0.003)


def prop_cassette_recorder(name, hand_pos, col, parent):
    """Đặng Quốc Hưng (1996): Retro 1990s handheld Walkman / cassette recorder."""
    body_mat = make_cloth_mat(f"{name}_RecorderBody", "#232528", kind="windbreaker")
    silver = make_metal_mat(f"{name}_RecorderMetal", "#9EA3A8", roughness=0.35)
    tape_w = make_cloth_mat(f"{name}_TapeWindow", "#4C5862", kind="silk")

    c = hand_pos + Vector((0.0, -0.06, 0.01))
    create_box_mesh(f"{name}_CassetteRec", c, (0.092, 0.036, 0.135), col, parent=parent, mat=body_mat, rot_euler=(0.25, 0.0, -0.22), bevel=0.005)
    create_box_mesh(f"{name}_RecWindow", c + Vector((0.0, -0.019, 0.01)), (0.066, 0.006, 0.048), col, parent=parent, mat=tape_w, rot_euler=(0.25, 0.0, -0.22))
    # Two cassette reel hubs + top buttons
    for dx in (-0.016, 0.016):
        create_sphere_mesh(f"{name}_Reel_{dx:.3f}", c + Vector((dx, -0.022, 0.01)), (0.007, 0.004, 0.007), col, parent=parent, mat=silver)
    create_box_mesh(f"{name}_RecButtons", c + Vector((0.0, 0.0, 0.072)), (0.068, 0.016, 0.012), col, parent=parent, mat=silver, rot_euler=(0.25, 0.0, -0.22))


def prop_silver_bracelet_and_drawing(name, skel, col, parent):
    """Đặng Thu Thảo (8yo): Silver bangle with tiny bell (#D7DDE0) on wrist + child's drawing of the 5-bay house."""
    silver = make_metal_mat(f"{name}_SilverBangle", "#D7DDE0", roughness=0.22, metallic=0.95)
    paper = make_cloth_mat(f"{name}_DrawingPaper", "#F0E9DA", kind="cotton")
    crayon = make_cloth_mat(f"{name}_DrawingInk", "#5A4638", kind="cotton")

    # Silver bracelet + bell on right wrist
    wr = skel["r_wrist"]
    b_pts = []
    for i in range(17):
        a = 2.0 * math.pi * i / 16
        b_pts.append(wr + Vector((math.cos(a) * 0.024, math.sin(a) * 0.024, 0.0)))
    create_tube(f"{name}_SilverBracelet", b_pts, [0.0032] * len(b_pts), col, parent=parent, mat=silver, segs=6, subsurf=1)
    create_sphere_mesh(f"{name}_SilverBell", wr + Vector((0.0, -0.028, -0.010)), (0.009, 0.009, 0.009), col, parent=parent, mat=silver)

    # Sketch sheet held gently between both hands
    mid = (skel["l_wrist"] + skel["r_wrist"]) * 0.5 + Vector((0.0, -0.065, -0.01))
    create_box_mesh(f"{name}_HouseDrawing", mid, (0.21, 0.004, 0.15), col, parent=parent, mat=paper, rot_euler=(0.22, 0.0, 0.0))
    # Simple sketched 5-bay roof & two stick figures next to pillar (storytelling clue!)
    roof = [
        mid + Vector((-0.075, -0.004, 0.01)),
        mid + Vector((0.0, -0.004, 0.052)),
        mid + Vector((0.075, -0.004, 0.01)),
    ]
    create_tube(f"{name}_DrawRoof", roof, [0.0025] * 3, col, parent=parent, mat=crayon, segs=4, subsurf=0)
    for sx in (-0.025, 0.025):
        create_tube(f"{name}_DrawTwin_{sx:.3f}", [mid + Vector((sx, -0.004, 0.005)), mid + Vector((sx, -0.004, -0.045))], [0.0025, 0.0025], col, parent=parent, mat=crayon, segs=4, subsurf=0)


def prop_ebony_cane_and_genealogy(name, skel, col, parent):
    """Đặng Công Tước: Glossy ebony wood cane (#3A2618) planted on floor + traditional genealogy book (gia phả)."""
    ebony = make_wood_mat(f"{name}_EbonyWood", "#3A2618", glossy=True)
    brass = make_metal_mat(f"{name}_CaneBrass", "#9A7E3A", roughness=0.32)
    book_mat = make_cloth_mat(f"{name}_GiaPhaCover", "#4C3728", kind="cotton", worn=True)
    pages_mat = make_cloth_mat(f"{name}_GiaPhaPages", "#E4D8BE", kind="cotton")

    # Ebony cane held in right hand (-X) down cleanly to Z=0.0
    rh = skel["r_wrist"] + Vector((-0.03, -0.05, 0.0))
    foot = Vector((rh.x - 0.04, rh.y - 0.04, 0.005))
    create_cylinder_mesh(f"{name}_EbonyCaneShaft", rh + Vector((0, 0, 0.04)), foot, 0.015, 0.011, col, parent=parent, mat=ebony)
    # Curved cane crook handle
    crook = [
        rh + Vector((0.0, 0.0, 0.035)),
        rh + Vector((0.0, -0.02, 0.078)),
        rh + Vector((0.0, 0.045, 0.088)),
        rh + Vector((0.0, 0.085, 0.055)),
    ]
    create_tube(f"{name}_CaneHandle", crook, [0.016, 0.017, 0.016, 0.013], col, parent=parent, mat=ebony, segs=10, subsurf=1)
    create_cylinder_mesh(f"{name}_CaneTip", foot + Vector((0, 0, 0.045)), foot, 0.012, 0.011, col, parent=parent, mat=brass)

    # Genealogy book (gia phả) held under left arm/hand (+X)
    lh = skel["l_wrist"] + Vector((0.01, -0.04, 0.02))
    create_box_mesh(f"{name}_GiaPhaBook", lh, (0.032, 0.17, 0.24), col, parent=parent, mat=book_mat, rot_euler=(0.15, -0.15, 0.12), bevel=0.003)
    create_box_mesh(f"{name}_GiaPhaPages", lh + Vector((0.002, -0.004, 0.0)), (0.024, 0.162, 0.232), col, parent=parent, mat=pages_mat, rot_euler=(0.15, -0.15, 0.12))


def prop_rice_basket_and_hairpin(name, skel, hl, col, parent):
    """Mận (16yo): Woven bamboo rice basket filled with pale rice (#E6DCC4) + carved wooden plum hairpin (#C89B6A)."""
    bamboo = make_wood_mat(f"{name}_BambooBasket", "#9E7A4C", roughness=0.78)
    rice = make_cloth_mat(f"{name}_RiceMound", "#E6DCC4", kind="knit")
    pin_wood = make_wood_mat(f"{name}_PlumHairpin", "#C89B6A", glossy=True)

    # Carved wooden plum-blossom hairpin piercing her hair bun!
    hh = skel["head_h"] * 0.50
    hw = skel["head_w"] * 0.50
    hd = skel["head_d"] * 0.50
    p0 = hl((-hw * 1.15, hd * 1.02, -hh * 0.22))
    p1 = hl((hw * 1.18, hd * 0.96, hh * 0.14))
    create_tube(f"{name}_TramGoPin", [p0, p1], [0.003, 0.0055], col, parent=parent, mat=pin_wood, segs=8, subsurf=1)
    # Carved 5-petal plum blossom finial at right end of hairpin
    fin = p1
    for i in range(5):
        a = 2.0 * math.pi * i / 5
        petal = fin + Vector((math.cos(a) * 0.011, 0.004, math.sin(a) * 0.011))
        create_sphere_mesh(f"{name}_PlumPetal_{i}", petal, (0.007, 0.004, 0.007), col, parent=parent, mat=pin_wood, segs=8, rings=6)

    # Woven bamboo rice basket cradled in both hands
    mid = (skel["l_wrist"] + skel["r_wrist"]) * 0.5 + Vector((0.0, -0.07, -0.02))
    create_cylinder_mesh(f"{name}_RiceBasket", mid + Vector((0, 0, 0.045)), mid + Vector((0, 0, -0.045)), 0.145, 0.095, col, parent=parent, mat=bamboo, segs=20)
    # Basket rim
    rim_pts = [mid + Vector((math.cos(2 * math.pi * i / 20) * 0.148, math.sin(2 * math.pi * i / 20) * 0.148, 0.045)) for i in range(21)]
    create_tube(f"{name}_BasketRim", rim_pts, [0.008] * len(rim_pts), col, parent=parent, mat=bamboo, segs=6, subsurf=1)
    # Mound of pale rice inside (#E6DCC4)
    create_sphere_mesh(f"{name}_RiceMound", mid + Vector((0, 0, 0.036)), (0.132, 0.132, 0.038), col, parent=parent, mat=rice, segs=16, rings=10)


def prop_thay_bay_ritual_gear(name, skel, col, parent):
    """Thầy Bày: Carved wooden fish (mõ gỗ), mallet, cracked bronze bell, and spool of red thread (#B3202A)."""
    wood = make_wood_mat(f"{name}_MoWood", "#4A2E1E", roughness=0.58)
    bronze = make_metal_mat(f"{name}_CrackedBell", "#8A7648", roughness=0.45, metallic=0.88)
    red_t = make_cloth_mat(f"{name}_RedThreadSpool", "#B3202A", kind="cotton")

    # Wooden fish (mõ) held in left hand (+X)
    lh = skel["l_wrist"] + Vector((0.0, -0.075, 0.01))
    create_sphere_mesh(f"{name}_MoGo", lh, (0.075, 0.088, 0.068), col, parent=parent, mat=wood, segs=18, rings=12)
    # Carved mouth slit along side of wooden fish
    slit_mat = make_cloth_mat(f"{name}_MoSlit", "#0C0908", kind="cotton")
    create_box_mesh(f"{name}_MoSlit", lh + Vector((0.0, -0.068, -0.005)), (0.12, 0.04, 0.015), col, parent=parent, mat=slit_mat)

    # Cracked ritual handbell + wooden striker held in right hand (-X)
    rh = skel["r_wrist"] + Vector((0.0, -0.06, 0.01))
    create_cylinder_mesh(f"{name}_BellHandle", rh + Vector((0, 0, 0.065)), rh + Vector((0, 0, -0.01)), 0.009, 0.011, col, parent=parent, mat=bronze)
    create_cylinder_mesh(f"{name}_BellBody", rh + Vector((0, 0, -0.01)), rh + Vector((0, 0, -0.10)), 0.016, 0.052, col, parent=parent, mat=bronze, segs=16)
    # Dark crack line down bell surface
    create_tube(
        f"{name}_BellCrack",
        [rh + Vector((0.016, -0.012, -0.02)), rh + Vector((0.028, -0.025, -0.055)), rh + Vector((0.044, -0.032, -0.098))],
        [0.0022, 0.0028, 0.0032], col, parent=parent, mat=slit_mat, segs=4, subsurf=0
    )

    # Spool of red thread (#B3202A) tucked at hip
    sp = skel["r_hip"] + Vector((-0.09, -0.04, 0.05))
    create_cylinder_mesh(f"{name}_RedSpool", sp + Vector((0, 0, 0.032)), sp + Vector((0, 0, -0.032)), 0.024, 0.024, col, parent=parent, mat=red_t)


def prop_do_can_medicine_gear(name, skel, hl, col, parent):
    """Ông Đồ Cẩn: Round vintage glasses, wooden medicine box (hòm thuốc) with herbal green accents (#4F7A52), brass apothecary scale."""
    frame_m = make_metal_mat(f"{name}_GlassesFrame", "#3E3B38", roughness=0.35)
    box_w = make_wood_mat(f"{name}_MedBoxWood", "#4A3628")
    herb_g = make_cloth_mat(f"{name}_HerbGreen", "#4F7A52", kind="cotton")
    brass = make_metal_mat(f"{name}_ScaleBrass", "#9F8442", roughness=0.32)

    # Round spectacles on nose bridge
    prop_round_glasses(name, skel, hl, col, parent, frame_hex="#3E3B38", tied_thread=False)

    # Traditional wooden medicine box (hòm thuốc) carried by left hand (+X)
    lh = skel["l_wrist"] + Vector((0.02, -0.03, -0.14))
    create_box_mesh(f"{name}_MedicineBox", lh, (0.14, 0.28, 0.22), col, parent=parent, mat=box_w, bevel=0.008)
    # Herbal cloth wrap / medicinal label band (#4F7A52) on box
    create_box_mesh(f"{name}_MedicineBoxHerbBand", lh + Vector((0.0, 0.0, 0.02)), (0.146, 0.286, 0.048), col, parent=parent, mat=herb_g)
    # Carry handle
    h_pts = [
        lh + Vector((0.0, -0.07, 0.11)),
        lh + Vector((0.0, -0.05, 0.165)),
        lh + Vector((0.0, 0.05, 0.165)),
        lh + Vector((0.0, 0.07, 0.11)),
    ]
    create_tube(f"{name}_MedBoxHandle", h_pts, [0.007] * 4, col, parent=parent, mat=brass, segs=6, subsurf=1)
    # Small brass latch
    create_box_mesh(f"{name}_MedBoxLatch", lh + Vector((0.072, 0.0, 0.05)), (0.008, 0.036, 0.032), col, parent=parent, mat=brass)


def prop_round_glasses(name, skel, hl, col, parent, frame_hex="#54504A", tied_thread=False):
    """Round wire-frame glasses (Ông Đồ Cẩn; and Đặng Văn Thọ with thread tied around temple/bridge!)."""
    fmat = make_metal_mat(f"{name}_GlassesMetal", frame_hex, roughness=0.38)
    hh = skel["head_h"] * 0.50
    hw = skel["head_w"] * 0.50
    hd = skel["head_d"] * 0.50
    ex = hw * 0.31
    ey = -hd * 0.96
    ez = hh * 0.08
    rad = hw * 0.24

    for side, tag in ((+1, "L"), (-1, "R")):
        pts = []
        for i in range(19):
            a = 2.0 * math.pi * i / 18
            pts.append(hl((side * ex + math.cos(a) * rad, ey, ez + math.sin(a) * rad)))
        create_tube(f"{name}_LensRim_{tag}", pts, [0.0024] * len(pts), col, parent=parent, mat=fmat, segs=6, subsurf=1)
        # Temple arm back to ear
        t_pts = [
            hl((side * (ex + rad), ey, ez + rad * 0.15)),
            hl((side * hw * 0.96, hd * 0.02, ez + rad * 0.10)),
            hl((side * hw * 0.94, hd * 0.18, ez - rad * 0.35)),
        ]
        create_tube(f"{name}_GlassesTemple_{tag}", t_pts, [0.0020] * 3, col, parent=parent, mat=fmat, segs=6, subsurf=1)

    # Nose bridge
    create_tube(
        f"{name}_GlassesBridge",
        [hl((-ex + rad, ey, ez + rad * 0.15)), hl((0.0, ey - 0.006, ez + rad * 0.25)), hl((ex - rad, ey, ez + rad * 0.15))],
        [0.0022] * 3, col, parent=parent, mat=fmat, segs=6, subsurf=1
    )

    if tied_thread:
        # Đặng Văn Thọ signature detail: visible white/pale cotton thread wound tightly around glasses bridge & temple!
        th_mat = make_cloth_mat(f"{name}_GlassesThread", "#D8D2C5", kind="cotton")
        create_sphere_mesh(f"{name}_BridgeThreadWrap", hl((0.0, ey - 0.004, ez + rad * 0.22)), (0.009, 0.007, 0.007), col, parent=parent, mat=th_mat, segs=8, rings=6)
        create_sphere_mesh(f"{name}_TempleThreadWrap", hl((ex + rad * 0.98, ey + 0.015, ez + rad * 0.12)), (0.008, 0.014, 0.007), col, parent=parent, mat=th_mat, segs=8, rings=6)


def prop_thi_lua_details(name, skel, col, parent):
    """Thị Lụa: Faint bruised rope mark flush around neck + antique bronze mirror held in left hand."""
    rope_m = make_skin_mat(f"{name}_NeckRopeMark", "#6E524E", ghost=True)
    bronze = make_metal_mat(f"{name}_BronzeMirror", "#8C7644", roughness=0.28, metallic=0.92)
    nb = skel["neck_base"]
    nt = skel["neck_top"]
    nm = nb.lerp(nt, 0.52)
    r = skel["head_w"] * 0.315
    pts = [Vector((nm.x + math.cos(2 * math.pi * i / 20) * r, nm.y + math.sin(2 * math.pi * i / 20) * r, nm.z)) for i in range(21)]
    create_tube(f"{name}_NeckMark", pts, [0.0028] * len(pts), col, parent=parent, mat=rope_m, segs=6, subsurf=1)

    # Small round antique bronze mirror held gently in left hand (+X)
    lh = skel["l_wrist"] + Vector((0.0, -0.07, -0.02))
    create_cylinder_mesh(f"{name}_BronzeMirrorDisc", lh + Vector((0, -0.005, 0)), lh + Vector((0, 0.005, 0)), 0.056, 0.056, col, parent=parent, mat=bronze, segs=20)
    create_cylinder_mesh(f"{name}_BronzeMirrorHandle", lh + Vector((0, 0, -0.052)), lh + Vector((0, 0, -0.115)), 0.010, 0.008, col, parent=parent, mat=bronze)


def prop_tin_shackle_and_nail(name, skel, col, parent):
    """Đặng Công Tín: Heavy iron shackle & chain (#55585C) on ankle + iron carving nail in LEFT hand (+X)."""
    iron = make_metal_mat(f"{name}_IronChain", "#55585C", roughness=0.62, metallic=0.88)

    # Iron cuff around right ankle (-X)
    an = skel["r_ankle"]
    cuff = [an + Vector((math.cos(2 * math.pi * i / 16) * 0.048, math.sin(2 * math.pi * i / 16) * 0.048, 0.025)) for i in range(17)]
    create_tube(f"{name}_AnkleShackle", cuff, [0.010] * len(cuff), col, parent=parent, mat=iron, segs=8, subsurf=1)

    # Trailing iron chain pooling to the ground behind ankle
    chain_pts = [
        an + Vector((-0.045, 0.02, 0.025)),
        an + Vector((-0.14, 0.08, 0.015)),
        an + Vector((-0.24, 0.18, 0.014)),
        an + Vector((-0.18, 0.30, 0.014)),
    ]
    create_iron_chain(f"{name}_AnkleChain", chain_pts, col, parent=parent, mat=iron, link_len=0.042, link_w=0.022, wire_r=0.0045)

    # Iron carving nail held in LEFT hand (+X, Tín is left-handed!)
    lh = skel["l_wrist"] + Vector((-0.01, -0.08, 0.01))
    create_cylinder_mesh(f"{name}_CarvingNail", lh + Vector((0, 0.04, 0.02)), lh + Vector((-0.02, -0.07, -0.02)), 0.005, 0.0012, col, parent=parent, mat=iron, segs=6)


def prop_quy_trung_roots_and_chains(name, skel, col, parent):
    """Quỷ Trùng (Hào, 2.30m): Branching ironwood roots erupting from chest + Tín's heavy iron chains wrapped & dragged!"""
    root_wood = make_wood_mat(f"{name}_IronwoodRoots", "#382418", roughness=0.82)
    earth_m = make_cloth_mat(f"{name}_EarthClumps", "#2B1D14", kind="cotton", worn=True)
    iron = make_metal_mat(f"{name}_DraggedChain", "#55585C", roughness=0.60, metallic=0.88)

    ch = skel["chest"] + Vector((0.0, -0.10, -0.02))
    # 7 dramatic gnarled branching ironwood roots erupting asymmetrically from chest cavity!
    root_paths = [
        # Upward curling over left shoulder
        ([ch, ch + Vector((0.12, -0.10, 0.14)), ch + Vector((0.26, -0.04, 0.32)), ch + Vector((0.36, 0.08, 0.44))], [0.028, 0.022, 0.014, 0.005]),
        # Upward curling over right shoulder
        ([ch, ch + Vector((-0.14, -0.08, 0.16)), ch + Vector((-0.28, 0.02, 0.34)), ch + Vector((-0.34, 0.12, 0.48))], [0.026, 0.020, 0.013, 0.004]),
        # Jutting jaggedly forward-left
        ([ch + Vector((0.04, 0, -0.04)), ch + Vector((0.16, -0.18, 0.02)), ch + Vector((0.28, -0.24, -0.06)), ch + Vector((0.38, -0.20, -0.18))], [0.024, 0.018, 0.011, 0.004]),
        # Jutting jaggedly forward-right
        ([ch + Vector((-0.05, 0, -0.05)), ch + Vector((-0.18, -0.16, -0.04)), ch + Vector((-0.30, -0.22, -0.14)), ch + Vector((-0.35, -0.16, -0.26))], [0.024, 0.017, 0.010, 0.004]),
        # Twisting down around ribcage & belly
        ([ch + Vector((0.0, 0, -0.08)), ch + Vector((0.10, -0.14, -0.24)), ch + Vector((-0.08, -0.16, -0.44)), ch + Vector((-0.16, -0.08, -0.62))], [0.025, 0.020, 0.014, 0.005]),
        # Back-breaking dorsal root tendrils curving out behind hunched shoulders (iconic silhouette!)
        ([skel["chest"] + Vector((0.08, 0.14, 0.08)), skel["chest"] + Vector((0.22, 0.24, 0.22)), skel["chest"] + Vector((0.32, 0.30, 0.36))], [0.022, 0.014, 0.004]),
        ([skel["chest"] + Vector((-0.08, 0.14, 0.06)), skel["chest"] + Vector((-0.24, 0.22, 0.18)), skel["chest"] + Vector((-0.34, 0.26, 0.28))], [0.020, 0.013, 0.004]),
    ]
    for idx, (pts, rads) in enumerate(root_paths):
        create_tube(f"{name}_LimRoot_{idx}", pts, rads, col, parent=parent, mat=root_wood, segs=8, subsurf=1)

    # Dark burial soil core nestled in torn chest
    create_sphere_mesh(f"{name}_ChestEarth", ch + Vector((0, 0.03, -0.02)), (0.11, 0.07, 0.12), col, parent=parent, mat=earth_m, segs=12, rings=8)

    # Tín's heavy iron chain wrapped around Quỷ Trùng's wrist/torso and dragging across the floor!
    lw = skel["l_wrist"]
    drag_pts = [
        skel["waist"] + Vector((-0.18, -0.10, 0.08)),
        skel["waist"] + Vector((0.12, -0.14, 0.02)),
        lw + Vector((0.04, -0.02, 0.0)),
        lw + Vector((0.14, 0.04, -0.28)),
        Vector((lw.x + 0.22, lw.y + 0.18, 0.022)),
        Vector((lw.x + 0.36, lw.y + 0.42, 0.020)),
    ]
    create_iron_chain(f"{name}_TinDraggedChain", drag_pts, col, parent=parent, mat=iron, link_len=0.058, link_w=0.032, wire_r=0.0065)

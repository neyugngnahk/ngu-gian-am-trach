"""Build lookdev prompts from the project Bible. No model, network or Blender required."""

import argparse
import json
import re
import sys
from pathlib import Path


SKILL = Path(__file__).resolve().parent.parent
BIBLE = (SKILL / "references" / "master-prompt-bible.md").read_text(encoding="utf-8")
HOME_PREFIX, PAST, STUDIO = re.findall(r"```text\n(.*?)\n```", BIBLE.split("## 4.")[0], re.S)
SCENE = (
    'Cinematic storyboard frame for "Ngũ Gian Âm Trạch". Photorealistic Unreal Engine 5 '
    'Northern Vietnamese folk horror, natural Vietnamese facial anatomy, skin subsurface '
    'scattering, fine pores, woven PBR fabrics and organic seams. Subtle 35mm grain, '
    'faint humidity, cool moonlight rim (#7F95AB) against motivated amber practicals '
    '(#E0903E). Respect the era and practical lighting of the shot. Use the character '
    'render for identity, scale, clothing and prop design. The following pose, props '
    'and expression describe the reference at rest. Use the shot direction for staging, '
    'visibility, action, emotion and camera. Preserve anatomical left and right.'
)
MOTION = (
    'For movement, preserve the intended support or suspension and weight. Follow the indicated '
    'beat and perspective. Keep off-screen characters off-screen. No duplicate limbs, '
    'prop teleportation, sliding grips or camera-side hand swaps.'
)
NEGATIVE = (
    'anime, cartoon, toy-like plastic, Western fantasy, neon, text, watermark, HUD, '
    'crosshair, orange measurement lines, clipped bystanders'
)


def parse_entries():
    entries = {}
    for header, tag, body in re.findall(
        r"^### (.+)\n```text\n\[(Architecture|Character) Style Anchor\] (.*?)\n```",
        BIBLE, re.M,
    ):
        identifier, label = header.split(". ", 1)
        title, source = label.split(" — `", 1)
        filename = source.split("`")[0]
        if tag == "Character":
            kind = "character"
            filename = "renders_characters/" + filename
            style = {"08": "04", "10": "05", "12": "05"}.get(identifier, "03")
        else:
            kind = "house"
            style = "01" if identifier in {"01", "02", "11"} else "02"
        anchor, = (SKILL / "assets").glob(f"Lookdev_{style}_*.jpg")
        entries[kind, identifier] = (title, filename, anchor.name, body)
    return entries


ENTRIES = parse_entries()


def build(kind, identifier, *, storyboard=False, action=None, year=None):
    if (kind, identifier) not in ENTRIES:
        raise ValueError("Mã không có trong Bible. Dùng --list để xem danh sách.")
    title, filename, anchor, body = ENTRIES[kind, identifier]
    if kind == "house":
        if storyboard or action is not None:
            raise ValueError("Chỉ dùng --storyboard hoặc --action cho nhân vật.")
        parts = [HOME_PREFIX, body, "Negative prompt: " + NEGATIVE + ", altered floor plan."]
        if year == "1906":
            parts += [
                "Exclude later artifacts, including 1996 batteries, plaid scraps, "
                "tally marks and all 2026 traces. Preserve the historical floor plan.",
                PAST,
            ]
    else:
        if year is not None:
            raise ValueError("Mốc --year chỉ dùng cho kiến trúc. Nhân vật theo hồ sơ riêng.")
        if action is not None and not action.strip():
            raise ValueError("Mô tả hành động không được trống.")
        scene = storyboard or action is not None
        if scene:
            body = re.sub(r"(, clean| against clean| in clean) dark studio void\.", ".", body)
            body = body.replace("not visible from front", "visible only from a clear rear view")
        height = re.search(r"\d,\d{2} m", title)[0].replace(",", ".")
        parts = [SCENE if scene else STUDIO, body, f"Character reference height {height}."]
        negative = NEGATIVE + ", extra fingers, fused joints"
        if identifier in {"01", "04", "05", "09"}:
            parts.append(
                "A red teardrop birthmark belongs on the anatomical left nape only. "
                "Keep it hidden under clothing, hair or scarf and when facing the camera."
            )
        else:
            negative += ", red teardrop birthmark"
        if identifier != "08":
            negative += ", blood-maroon clothing"
        if identifier in {"05", "11"}:
            parts.append("Show the child fully clothed, safe, clean and unharmed.")
            negative += ", violence, blood, injury, corpses, gore, threatening contact"
        if identifier == "10":
            negative += ", white ghost dress, broken nails, warm feet"
        if identifier == "08":
            negative += ", horns, wings, Western demon anatomy, visible ball joints"
        if scene:
            parts.append(MOTION)
        if action:
            parts.append("Shot direction: " + action.strip())
        parts.append("Negative prompt: " + negative + ".")
    return {
        "title": title, "structure": filename, "style": "assets/" + anchor,
        "prompt": "\n\n".join(parts),
    }


def storyboard_prompts():
    return {key: build(kind, key, storyboard=True)["prompt"]
            for kind, key in ENTRIES if kind == "character"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    parser.add_argument("kind", nargs="?", choices=["character", "house"])
    parser.add_argument("id", nargs="?")
    modes.add_argument("--list", action="store_true", help="Liệt kê mã, ảnh gốc và ảnh mẫu.")
    parser.add_argument("--year", choices=["1906", "2026"], help="Thời kỳ kiến trúc.")
    parser.add_argument("--storyboard", action="store_true", help="Bố cục theo cảnh diễn.")
    parser.add_argument("--action", help="Chỉ dẫn diễn xuất trong cảnh.")
    parser.add_argument("--json", action="store_true", help="Kèm đường dẫn tương đối hai ảnh.")
    modes.add_argument("--export-storyboard", type=Path, metavar="FILE",
                       help="Ghi bộ 14 prompt diễn xuất vào tệp JSON.")
    args = parser.parse_args()
    if args.list or args.export_storyboard:
        if args.kind or args.year or args.storyboard or args.json or args.action is not None:
            parser.error("Dùng riêng --list hoặc --export-storyboard FILE.")
        if args.list:
            for (kind, key), (title, source, anchor, _) in ENTRIES.items():
                print(kind, key, title, source, "assets/" + anchor, sep="\t")
        else:
            data = json.dumps(storyboard_prompts(), ensure_ascii=False, indent=2)
            args.export_storyboard.write_text(data + "\n", encoding="utf-8")
        return
    if not (args.kind and args.id):
        parser.error("Cần loại và mã. Ví dụ: character 10 hoặc house 04b.")
    try:
        result = build(args.kind, args.id.zfill(2), storyboard=args.storyboard,
                       action=args.action, year=args.year)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else result["prompt"])


if __name__ == "__main__":
    main()

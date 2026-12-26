"""Measure original 1344x756 JPEG frames without alignment or resizing."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / ".agents/skills/ngu-gian-am-trach-lookdev/assets"

# Pixel rectangles at 1344 x 756, right and bottom bounds excluded.
SCENES = {
    "shrine": ("Lookdev_02_FPS_GianGiua_CotTran.jpg", {
        "Bình phong phải": (1180, 309, 1295, 451),
        "Sàn phải": (833, 645, 1090, 723),
        "Vôi sau bàn thờ": (473, 184, 601, 280),
        "Trụ ngang dây": (678, 175, 751, 450),
        "Thân dưới cột": (687, 470, 744, 589),
    }),
    "exterior": ("Lookdev_01_Exterior_SanGieng.jpg", {
        "Mái trái": (186, 246, 401, 411),
        "Mái phải": (726, 211, 850, 329),
        "Gạch sân": (780, 551, 867, 621),
        "Trời giữa khung": (389, 20, 809, 105),
    }),
}


def stats(rgb):
    y = rgb @ [0.2126, 0.7152, 0.0722]
    edges = np.concatenate([np.abs(np.diff(y, axis=i)).ravel() for i in (0, 1)])
    p10, median, p90 = np.percentile(y, [10, 50, 90])
    return {
        "mean_rgb": rgb.mean(axis=(0, 1)).round(3).tolist(),
        "median_y": float(median), "mean_y": float(y.mean()),
        "std_y": float(y.std()), "p90_minus_p10": float(p90-p10),
        "edge_mean": float(edges.mean()), "edge_p95": float(np.percentile(edges, 95))
    }


def sample(path, regions, expected=None):
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    if expected is not None and sha != expected:
        raise ValueError(f"Hash mismatch: {path}")
    with Image.open(path) as image:
        if image.size != (1344, 756) or image.mode != "RGB":
            raise ValueError(f"Expected RGB 1344x756: {path}")
        rgb = np.asarray(image)
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": sha,
            "full": stats(rgb),
            "regions": {name: stats(rgb[y:v, x:u])
                        for name, (x, y, u, v) in regions.items()}}


def main(check):
    result = {"size": [1344, 756], "units": "8-bit display code values",
              "luma_weights": [0.2126, 0.7152, 0.0722], "views": {}}
    if not check:
        log = json.loads((HERE / "shots/loads.json").read_text(encoding="utf8"))
        if log["origin"] != "http://127.0.0.1:8774/game02/":
            raise ValueError("Unexpected server")
        result["capture_date"] = log["date"]
    for view, (ref, regions) in SCENES.items():
        data = {"boxes": regions, "concept": sample(ART / ref, regions),
                "03": sample(ROOT / f"lookdev03/qa/shots/{view}.jpg", regions)}
        if not check:
            data["04"] = sample(HERE / f"shots/{view}.jpg", regions,
                                log["frames"][view]["sha256"])
        result["views"][view] = data
        for key in ("concept", "03", "04"):
            if key in data:
                print(view, key, "median Y", round(data[key]["full"]["median_y"], 2),
                      [round(v["median_y"], 1) for v in data[key]["regions"].values()])
    if not check:
        (HERE / "metrics.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+"\n", encoding="utf8")


if __name__ == "__main__":
    main("--check" in sys.argv)
